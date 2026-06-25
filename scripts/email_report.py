import smtplib
from email.message import EmailMessage

sender = "ampedbrian@gmail.com"
password = "B!@cktruck!4"
recipient = "ampedbrian@gmail.com"

msg = EmailMessage()
msg["Subject"] = "Pytest Test Report"
msg["From"] = sender
msg["To"] = recipient

msg.set_content("Attached is the latest pytest report.")

with open("reports/report.html", "rb") as f:
    msg.add_attachment(
        f.read(),
        maintype="text",
        subtype="html",
        filename="report.html"
    )

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
    smtp.login(sender, password)
    smtp.send_message(msg)

print("Email sent successfully.")