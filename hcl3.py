def route(event):
    match event:
        case {"type": "order", "amount":} if amt > 5000:
            return "fraud-check"

        case {"type": "order"}:
            return "orders-queue"

        case {"type": "click" | "view"}:
            return "clickstream"

        case _:
            return "dead-letter"


print(route({"type": "order", "amount": 9000}))
print(route({"type": "order", "amount": 1200}))
print(route({"type": "view", "page": "/home"}))
print(route({"kind": "unknown"}))
