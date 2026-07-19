import smtplib
from email.mime.text import MIMEText

EMAIL = "black.leaf.innovations25@gmail.com"
PASSWORD = "pyjm dlwo uspu daub"

def send_email(to_email, subject, body):
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = EMAIL
    msg['To'] = to_email

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(EMAIL, PASSWORD)
        server.send_message(msg)