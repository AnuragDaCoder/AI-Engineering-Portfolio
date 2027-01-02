from langchain_core.messages import HumanMessage
from langgraph.types import Command

from graph import build_refund_graph


def run_case(thread_id: str, prompt: str):
    app = build_refund_graph()
    config = {"configurable": {"thread_id": thread_id}}

    initial_state = {
        "messages": [HumanMessage(content=prompt)],
        "order": None,
        "refund_requested": False,
        "decision": "pending",
        "human_approved": None,
        "final_response": "",
    }

    result = app.invoke(initial_state, config=config)

    # Pause for real manager input if interrupt() fired
    snapshot = app.get_state(config)
    if snapshot.next:
        for task in snapshot.tasks:
            for intr in task.interrupts:
                print(f"[{thread_id}] PAUSED for review:", intr.value)

        answer = input(f"[{thread_id}] Approve refund? (y/n): ").strip().lower()
        approved = answer in ("y", "yes")
        result = app.invoke(Command(resume=approved), config=config)

    print(f"[{thread_id}] decision={result.get('decision')} | {result.get('final_response')}")


if __name__ == "__main__":
    run_case("t-auto", "I want a refund for order ORD-101")
    run_case("t-human", "Please refund order ORD-202")
    run_case("t-ineligible", "Refund request for ORD-303")