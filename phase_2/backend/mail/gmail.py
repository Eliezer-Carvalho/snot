import os
from pathlib import Path
from dotenv import load_dotenv
from fastapi_mail import ConnectionConfig, FastMail, MessageSchema, MessageType
from pydantic import EmailStr

env = Path (__file__).resolve ().parent / ".env"

load_dotenv (dotenv_path = env)

config = ConnectionConfig (
    MAIL_USERNAME = os.environ ["MAIL_USERNAME"],
    MAIL_PASSWORD = os.environ ["MAIL_PASSWORD"],
    MAIL_FROM = os.environ ["MAIL_FROM"],
    MAIL_PORT = int (os.environ ["MAIL_PORT"]),
    MAIL_SERVER = os.environ ["MAIL_SERVER"],
    MAIL_FROM_NAME = os.environ ["MAIL_FROM_NAME"],
    MAIL_STARTTLS = False,
    MAIL_SSL_TLS = True,
    USE_CREDENTIALS = True,
    VALIDATE_CERTS = True,
)

mail = FastMail (config)

async def send_email (recipients: list[EmailStr], subject: str, body: str) -> None:

    message = MessageSchema (subject = subject, recipients = recipients, body = body, subtype = MessageType.html)
    await mail.send_message (message)
