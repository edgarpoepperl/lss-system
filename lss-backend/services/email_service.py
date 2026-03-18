import os
import smtplib
from email.mime.text import MIMEText


SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

TO_EMAIL = os.getenv("TO_EMAIL")


def send_email(subject: str, body: str):

    if not EMAIL_USER or not EMAIL_PASSWORD or not TO_EMAIL:
        raise ValueError("Email-Konfiguration fehlt (ENV Variablen).")

    msg = MIMEText(body)

    msg["Subject"] = subject
    msg["From"] = EMAIL_USER
    msg["To"] = TO_EMAIL

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(EMAIL_USER, EMAIL_PASSWORD)
        server.send_message(msg)