import time
import pandas as pd

from email_reader import read_unseen_emails
from email_sender import send_email
from rag_engine import get_rag_reply
from safety import safety_check

# Load Knowledge Base
df = pd.read_csv("data/knowledge_base.csv")


def run_agent():
    print("====================================")
    print(" AI Email Automation System Started ")
    print("====================================")

    while True:
        try:
            print("\nChecking for new emails...")

            emails = read_unseen_emails()

            if len(emails) == 0:
                print("No new emails found.")
            else:
                print(f"{len(emails)} new email(s) found.")

            for mail in emails:

                sender = mail["from"]
                subject = mail["subject"]
                body = mail["body"]

                print("\n--------------------------------")
                print("From :", sender)
                print("Subject :", subject)
                print("--------------------------------")

                query = subject + "\n" + body

                # Generate AI Reply
                reply = get_rag_reply(query, df)

                # If AI fails
                if reply is None or reply.strip() == "":
                    print("AI reply failed. Using default reply.")

                    reply = """
Hello,

Thank you for your email.

We have received your message successfully.
Our team will review it and get back to you shortly.

Regards,
AI Email Automation System
"""

                # Safety Check
                if safety_check(reply):

                    send_email(
                        sender,
                        "Re: " + subject,
                        reply
                    )

                    print("Reply Sent Successfully.")

                else:
                    print("Unsafe reply blocked.")

            print("Waiting 60 seconds...\n")
            time.sleep(60)

        except Exception as e:
            print("System Error:", e)
            time.sleep(30)