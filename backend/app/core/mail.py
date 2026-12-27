import logging
import smtplib
from email.message import EmailMessage

from app.core.config import settings

logger = logging.getLogger("bearlingo.mail")


def send(to: str, subject: str, body: str) -> None:
    if not settings.smtp_host:
        if settings.environment != "development":
            logger.error("Chưa cấu hình SMTP, không gửi được email")
            return
        logger.warning("[DEV] Email tới %s: %s", to, body)
        return
    msg = EmailMessage()
    msg["From"], msg["To"], msg["Subject"] = settings.mail_from, to, subject
    msg.set_content(body)
    with smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=10) as s:
        s.starttls()
        if settings.smtp_user:
            s.login(settings.smtp_user, settings.smtp_password)
        s.send_message(msg)
