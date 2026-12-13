from managed_deepagents import define_deep_agent
from tools.metrices import get_product_metrics
from tools.send_email import send_email

agent = define_deep_agent(
    name="my-first-agent",
    model="openai:gpt-6-luna",
    tools=[get_product_metrics, send_email],
    interrupt_on={
        "send_email": {
            "allowed_decisions": ["approve", "reject"],
            "description": "Review the recipient, subject, and message before sending.",
        }
    },
)
