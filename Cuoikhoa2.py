import json
import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from jinja2 import Template
from dotenv import load_dotenv

# Load .env
load_dotenv()

SENDER_EMAIL = os.getenv("FROM_EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")

RECEIVER_EMAIL = "hngo0131@gmail.com"
SUBJECT = "Bảng điểm học kỳ 1 - Lớp 7/4"

# Load HTML template
with open("Cuoikhoa1.html", "r", encoding="utf-8") as f:
    template = Template(f.read())

# Load JSON data
with open("Cuoikhoa1.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Nếu JSON là list thì lấy phần tử đầu
if isinstance(data, list):
    data = data[0]

# Render HTML
html_content = template.render(**data)

# Send email
with smtplib.SMTP("smtp.gmail.com", 587) as server:
    server.starttls()
    server.login(SENDER_EMAIL, APP_PASSWORD)

    msg = MIMEMultipart("alternative")
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL
    msg["Subject"] = SUBJECT

    msg.attach(MIMEText(html_content, "html"))

    server.send_message(msg)

print("✅ Email sent successfully")
