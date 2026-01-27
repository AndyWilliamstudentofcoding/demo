import json
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from jinja2 import Environment, FileSystemLoader
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

SENDER_EMAIL = os.getenv("FROM_EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")

RECEIVER_EMAIL = "hngo0131@gmail.com"
SUBJECT = "Thông báo nghỉ học"

# Setup Jinja2
env = Environment(
    loader=FileSystemLoader("templates"),
    autoescape=True
)

template = env.get_template("notice.html")

# Load JSON data
with open("data/notice.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Nếu JSON là list → lấy phần tử đầu
if isinstance(data, list):
    data = data[0]

# Render HTML
html_content = template.render(data)

# Send email
msg = MIMEMultipart("alternative")
msg["From"] = SENDER_EMAIL
msg["To"] = RECEIVER_EMAIL
msg["Subject"] = SUBJECT
msg.attach(MIMEText(html_content, "html"))

with smtplib.SMTP("smtp.gmail.com", 587) as server:
    server.starttls()
    server.login(SENDER_EMAIL, APP_PASSWORD)
    server.send_message(msg)

print("✅ Email sent successfully")