from pydantic import EmailStr
import smtplib
import logging

from app.core.config import setting
from app.services.worker import celery_app
from app.services.email_templates import create_confinformation_email_template

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


@celery_app.task
def send_email_task(username: str, email_to: EmailStr):
    msg_content = create_confinformation_email_template(username, email_to)
    with smtplib.SMTP(setting.SMTP_HOST, setting.SMTP_PORT) as server:
        server.send_message(msg_content)

    logger.info("Email sent to %s", email_to)
    return {"status": "sent", "email": email_to}