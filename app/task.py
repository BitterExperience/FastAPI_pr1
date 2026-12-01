from pydantic import EmailStr
import smtplib
import logging

from app.core.config import setting
from app.worker import celery_app
from app.email_templates import create_confinformation_email_template

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


@celery_app.task
def send_email_task(username: str, email_to: EmailStr):
    send_email_to = setting.SMTP_USER
    msg_content = create_confinformation_email_template(username, email_to)

    with smtplib.SMTP_SSL(setting.SMTP_HOST, setting.SMTP_PORT) as server:
        server.login(setting.SMTP_USER, setting.SMTP_PASS)
        server.send_message(msg_content, send_email_to)

    logger.info("Email sent to %s", email_to)
    return {"status": "sent", "email": email_to}