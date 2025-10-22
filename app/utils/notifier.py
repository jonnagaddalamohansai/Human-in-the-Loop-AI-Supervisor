# app/utils/notifier.py
def notify_customer_simulated(customer_name: str, message: str):
    print(f"[CUSTOMER NOTIFY] {customer_name}: {message}")

def notify_supervisor_simulated(request_id: int, question: str):
    print(f"[SUPERVISOR NOTIFY] Request {request_id}: {question}")
