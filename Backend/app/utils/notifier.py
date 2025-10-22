import asyncio
import aiohttp

async def notify_supervisor_simulated(request_id: str, question: str):
    # Simulate a text/Slack/email: for now, console log
    print(f"[NOTIFY] Hey supervisor — need help for request {request_id}: \"{question}\"")
    # Example: you could POST to a webhook here:
    # async with aiohttp.ClientSession() as sess:
    #     await sess.post("https://example.com/webhook", json={ ... })

def notify_customer_simulated(customer_name: str, message: str):
    # Immediately "text" the customer via console
    target = customer_name or "Caller"
    print(f"[TO CUSTOMER] ({target}): {message}")
