import os
import smtplib
import filetype
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

email_password=os.getenv("password")
email_Sender=os.getenv("Sender")
email_reciever=os.getenv("reciever")


def send_email(image_path):
    email_message=EmailMessage()
    email_message["Subject"]="New customer showed up!"
    email_message.set_content("just saw a new customer..")

    with open(image_path, "rb") as file:
        content=file.read()

    kind = filetype.guess(content)
    if kind is not None:
        subtype = kind.extension
    else:
        subtype = "octet-stream"  # fallback

    email_message.add_attachment(content, maintype="image", subtype=subtype)
    gmail=smtplib.SMTP("smtp.gmail.com", 587)
    gmail.ehlo()
    gmail.starttls()
    gmail.login(email_Sender, email_password)
    gmail.sendmail(email_Sender, email_reciever, email_message.as_string())
    gmail.quit()

if __name__=="__main__":
    send_email(image_path="images/5.png")
