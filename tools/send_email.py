import os
import smtplib
import ssl
from email.message import EmailMessage

from langchain.tools import tool


@tool
def send_email(to: str, subject: str, body: str) -> str:
    """Send an email after the user approves the proposed message."""
    if not to.strip():
        raise ValueError("The recipient address cannot be empty.")
    if not subject.strip():
        raise ValueError("The email subject cannot be empty.")
    if not body.strip():
        raise ValueError("The email body cannot be empty.")

    required_settings = (
        "SMTP_HOST",
        "SMTP_USERNAME",
        "SMTP_PASSWORD",
        "SMTP_FROM_EMAIL",
    )
    missing_settings = [name for name in required_settings if not os.getenv(name)]
    if missing_settings:
        raise ValueError(
            "Missing email configuration: " + ", ".join(missing_settings)
        )

    use_ssl_value = os.getenv("SMTP_USE_SSL", "false").strip().lower()
    if use_ssl_value not in {"true", "false"}:
        raise ValueError("SMTP_USE_SSL must be 'true' or 'false'.")
    use_ssl = use_ssl_value == "true"

    default_port = "465" if use_ssl else "587"
    try:
        port = int(os.getenv("SMTP_PORT", default_port))
    except ValueError as exc:
        raise ValueError("SMTP_PORT must be a valid port number.") from exc

    message = EmailMessage()
    message["From"] = os.environ["SMTP_FROM_EMAIL"]
    message["To"] = to.strip()
    message["Subject"] = subject.strip()
    message.set_content(body)

    context = ssl.create_default_context()
    host = os.environ["SMTP_HOST"]
    username = os.environ["SMTP_USERNAME"]
    password = os.environ["SMTP_PASSWORD"]

    if use_ssl:
        with smtplib.SMTP_SSL(host, port, context=context, timeout=30) as server:
            server.login(username, password)
            server.send_message(message)
    else:
        with smtplib.SMTP(host, port, timeout=30) as server:
            server.starttls(context=context)
            server.login(username, password)
            server.send_message(message)

    return f"Email sent to {to.strip()}."
