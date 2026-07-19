import imaplib
import email

EMAIL = "black.leaf.innovations25@gmail.com"
PASSWORD = "pyjm dlwo uspu daub" 

def read_unseen_emails():
    mail = imaplib.IMAP4_SSL("imap.gmail.com")
    mail.login(EMAIL, PASSWORD)
    mail.select("inbox")

    status, messages = mail.search(None, 'UNSEEN')
    email_list = []

    for num in messages[0].split():
        status, data = mail.fetch(num, "(RFC822)")
        msg = email.message_from_bytes(data[0][1])

        subject = msg["subject"]
        from_email = msg["from"]

        body = ""
        if msg.is_multipart():
            for part in msg.walk():
                if part.get_content_type() == "text/plain":
                    body = part.get_payload(decode=True).decode()
        else:
            body = msg.get_payload(decode=True).decode()

        email_list.append({
            "subject": subject,
            "from": from_email,
            "body": body
        })

    return email_list