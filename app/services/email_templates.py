from email.message import EmailMessage
from app.core.config import setting
from pydantic import EmailStr


def create_confinformation_email_template(
        username: str,
        email_to: EmailStr
):
    email = EmailMessage()
    email["Subject"] = "Подтверждение регистрации"
    email["From"] = setting.SMTP_USER
    email["To"] = email_to
    email.set_content(
        f"""<h1>Подтверждение бронирования</h1>
            Вы {username} зарегистрировалиcь!
""",
        subtype="html"
    )
    return email
