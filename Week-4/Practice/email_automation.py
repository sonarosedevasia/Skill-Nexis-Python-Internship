
import smtplib
from email.message import EmailMessage
from getpass import getpass

sender_email = input("Enter sender email: ")
password = getpass("Enter Gmail app password: ")
receiver_email = input("Enter receiver email: ")

subject = input("Enter email subject: ")
body = input("Enter email message: ")

message = EmailMessage()
message["From"] = sender_email
message["To"] = receiver_email
message["Subject"] = subject
message.set_content(body)

try:
    with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as server:
        server.ehlo()
        server.starttls()
        server.ehlo()
        server.login(sender_email, password)
        server.send_message(message)

    print("Email sent successfully!")

except Exception as e:
    print("Failed to send email:", e)
