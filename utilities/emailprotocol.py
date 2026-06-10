import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from utilities.reviewBotConfig import *



def sendEmail(subject, body, TO_EMAIL):
    # BUILD MESSAGE
    msg = MIMEMultipart()
    msg["From"] = GMAIL_ADDRESS
    msg["To"] = TO_EMAIL
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    # SEND EMAIL
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(GMAIL_ADDRESS, APP_PASSWORD)
            server.send_message(msg)

        print("✅ Email sent successfully!")
    except Exception as e:
        print(f"❌ Error: {e}")
        #add some way to notify me if this doesn't work
