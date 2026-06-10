import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# =====================
# CONFIG
# =====================

GMAIL_ADDRESS = "aravm0720@gmail.com"
APP_PASSWORD = "gthbyfxpdsicprvm"

TO_EMAIL = "eshan.s.jolly@gmail.com"

# =====================
# EMAIL CONTENT
# =====================

subject = "ReviewBot Test Email"

body = """
Hi,

This is a test email sent automatically from the official ReviewBot prototype.

(boutta prank ts outta fuasset w/ this)

Thanks,
ReviewBot
"""

# =====================
# BUILD MESSAGE
# =====================

msg = MIMEMultipart()
msg["From"] = GMAIL_ADDRESS
msg["To"] = TO_EMAIL
msg["Subject"] = subject

msg.attach(MIMEText(body, "plain"))

# =====================
# SEND EMAIL
# =====================

try:
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(GMAIL_ADDRESS, APP_PASSWORD)
        server.send_message(msg)

    print("✅ Email sent successfully!")

except Exception as e:
    print(f"❌ Error: {e}")