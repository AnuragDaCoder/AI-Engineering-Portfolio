import json
from langchain_core.tools import tool

ORDERS = {
    "ORD-101": {
        "order_id": "ORD-101",
        "item": "Wireless Headphones",
        "amount": 1899,
        "status": "Delivered",
        "days_since_delivery": 5,
    },
    "ORD-202": {
        "order_id": "ORD-202",
        "item": "Mechanical Keyboard",
        "amount": 4999,
        "status": "Delivered",
        "days_since_delivery": 7,
    },
    "ORD-303": {
        "order_id": "ORD-303",
        "item": "Desk Lamp",
        "amount": 1299,
        "status": "Delivered",
        "days_since_delivery": 25,
    },
}

POLICIES = [
    "Orders are eligible for a refund within 14 days of delivery if status is Delivered.",
    "Refunds under INR 2,500 are auto-approved.",
    "Refunds of INR 2,500 or more require manager approval.",
]


@tool
def lookup_order(order_id: str) -> str:
    """Look up an order's status, delivery age, item, and amount by order ID."""
    order = ORDERS.get(order_id.upper())
    if not order:
        return json.dumps({"found": False, "order_id": order_id})
    return json.dumps({"found": True, "order": order})


@tool
def search_refund_policy(query: str) -> str:
    """Search refund eligibility rules and approval thresholds."""
    q = query.lower()
    matches = [p for p in POLICIES if any(word in p.lower() for word in q.split())]
    return json.dumps({"query": query, "policies": matches or POLICIES})