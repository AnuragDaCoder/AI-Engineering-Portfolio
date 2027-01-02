import json
import os
from typing import Any, Literal, TypedDict

from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_ollama import ChatOllama
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import interrupt

from tools import lookup_order, search_refund_policy


class RefundState(TypedDict):
    messages: list[BaseMessage]
    order: dict[str, Any] | None
    refund_requested: bool
    decision: Literal["pending", "auto_approved", "needs_human", "approved", "rejected", "ineligible"]
    human_approved: bool | None
    final_response: str


TOOLS = [lookup_order, search_refund_policy]
TOOLS_BY_NAME = {t.name: t for t in TOOLS}
print("TOOLS_BY_NAME",TOOLS_BY_NAME)
SYSTEM_PROMPT = """You are a refund support agent.
1. Always use lookup_order when the user mentions an order ID.
2. Always use search_refund_policy before explaining refund rules or eligibility.
3. Never approve or reject a refund in prose alone—gather the order and policy first.
"""


def _get_llm():
    model_name = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")
    return ChatOllama(model=model_name, temperature=0).bind_tools(TOOLS)


def agent_node(state: RefundState) -> dict[str, Any]:
    llm = _get_llm()
    messages = [SystemMessage(content=SYSTEM_PROMPT), *state["messages"]]
    response = llm.invoke(messages)

    user_text = " ".join(
        m.content.lower() for m in state["messages"] if isinstance(m, HumanMessage)
    )
    refund_requested = state.get("refund_requested", False) or ("refund" in user_text)

    return {
        "messages": [*state["messages"], response],
        "refund_requested": refund_requested,
    }


def should_call_tools(state: RefundState) -> Literal["tools", "evaluate_refund"]:
    last = state["messages"][-1]
    if isinstance(last, AIMessage) and last.tool_calls:
        return "tools"
    return "evaluate_refund"


def tools_node(state: RefundState) -> dict[str, Any]:
    last = state["messages"][-1]
    order_data = state.get("order")
    new_messages: list[BaseMessage] = []

    for call in last.tool_calls:
        tool_fn = TOOLS_BY_NAME[call["name"]]
        raw_result = tool_fn.invoke(call["args"])
        new_messages.append(ToolMessage(content=str(raw_result), tool_call_id=call["id"]))

        if call["name"] == "lookup_order":
            parsed = json.loads(raw_result)
            if parsed.get("found"):
                order_data = parsed["order"]

    return {
        "messages": [*state["messages"], *new_messages],
        "order": order_data,
    }


def evaluate_refund_node(state: RefundState) -> dict[str, Any]:
    order = state.get("order")
    refund_requested = state.get("refund_requested", False)

    if not refund_requested or not order:
        last_ai = next((m.content for m in reversed(state["messages"]) if isinstance(m, AIMessage)), "")
        return {"decision": "pending", "final_response": last_ai}

    eligible = order.get("status") == "Delivered" and order.get("days_since_delivery", 999) <= 14
    if not eligible:
        return {
            "decision": "ineligible",
            "final_response": (
                f"Order {order['order_id']} is not eligible for a refund "
                f"(status={order.get('status')}, days_since_delivery={order.get('days_since_delivery')})."
            ),
        }

    amount = float(order.get("amount", 0))
    if amount < 2500:
        return {
            "decision": "auto_approved",
            "human_approved": True,
            "final_response": (
                f"Refund auto-approved for {order['order_id']} ({order['item']}, "
                f"INR {amount:.0f} < 2,500)."
            ),
        }

    return {"decision": "needs_human"}


def route_after_eval(state: RefundState) -> Literal["human_review", "finalize"]:
    if state.get("decision") == "needs_human":
        return "human_review"
    return "finalize"


def human_review_node(state: RefundState) -> dict[str, Any]:
    order = state["order"]
    decision = interrupt({
        "reason": "Refund amount >= INR 2,500 requires manager approval",
        "order_id": order["order_id"],
        "item": order["item"],
        "amount": order["amount"],
    })

    approved = bool(decision)
    if approved:
        msg = f"Manager approved refund for {order['order_id']} (INR {order['amount']})."
        return {"human_approved": True, "decision": "approved", "final_response": msg}

    msg = f"Manager rejected refund for {order['order_id']} (INR {order['amount']})."
    return {"human_approved": False, "decision": "rejected", "final_response": msg}


def finalize_node(state: RefundState) -> dict[str, Any]:
    return {"final_response": state.get("final_response", "Done.")}


def build_refund_graph():
    builder = StateGraph(RefundState)

    builder.add_node("agent", agent_node)
    builder.add_node("tools", tools_node)
    builder.add_node("evaluate_refund", evaluate_refund_node)
    builder.add_node("human_review", human_review_node)
    builder.add_node("finalize", finalize_node)

    builder.add_edge(START, "agent")
    
    builder.add_conditional_edges("agent", should_call_tools)
    builder.add_edge("tools", "agent")
    builder.add_conditional_edges("evaluate_refund", route_after_eval)
    builder.add_edge("human_review", "finalize")
    builder.add_edge("finalize", END)



    print("builder-->",builder)
    checkpointer = MemorySaver()
    return builder.compile(checkpointer=checkpointer)