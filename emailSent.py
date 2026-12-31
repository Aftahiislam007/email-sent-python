import os
import smtplib
import ssl
from email.message import EmailMessage
from getpass import getpass


test = "Life is what happens to us while we are making other plans."
recipient = "rahat1997khan@gmail.com"


def main():
    sender = os.getenv("GMAIL_SENDER") or input("Sending Gmail address: ").strip()
    password = os.getenv("GMAIL_APP_PASSWORD") or getpass("Google app password: ")
    if not sender or not password.strip():
        raise SystemExit("A sender and app password are required.")

    message = EmailMessage()
    message["From"] = sender
    message["To"] = recipient
    message["Subject"] = "Python email test"
    message.set_content(test)

    context = ssl.create_default_context()
    # This Mac's default hostname resolves to an ip6.arpa name; Gmail dropped logins that used it.
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, local_hostname="localhost", context=context, timeout=20) as smtp:
        smtp.login(sender, password.replace(" ", ""))
        smtp.send_message(message)
        print(f"Gmail accepted the email for {recipient}.")


if __name__ == "__main__":
    main()