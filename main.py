import datetime as dt
import random
import smtplib
from email.message import EmailMessage
from collections import defaultdict
import os

import pandas as pd

PLACEHOLDER = "[NAME]"
MY_EMAIL = os.getenv("MY_EMAIL")
MY_PASSWORD = os.getenv("MY_PASSWORD")

if not MY_EMAIL or not MY_PASSWORD:
    raise SystemExit("Missing MY_EMAIL or MY_PASSWORD environment variable.")

today = dt.datetime.now()
current_date = (today.month, today.day)

data = pd.read_csv('birthdays.csv')

birthdays = defaultdict(list)
for row in data.to_dict("records"):

    key = (int(row["month"]),int(row["day"]))
    birthdays[key].append({"name": str(row["name"]), "email": str(row["email"])})

people_today = birthdays.get(current_date, [])
print(people_today)

if people_today:
    # 1. Prepare all the messages first (no internet needed)
    messages = []
    for person in people_today:
        template_number = random.randint(1, 3)
        with open(f"letter_templates/letter_{template_number}.txt") as file:
            letter = file.read()

        msg = EmailMessage()
        msg["Subject"] = "Happy Birthday!"
        msg["From"] = MY_EMAIL
        msg["To"] = person["email"]
        msg.set_content(letter.replace(PLACEHOLDER, person["name"]))
        messages.append(msg)
    print(messages)
    # 2. Only the sending part goes in the try
    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as connection:
            connection.starttls()
            connection.login(user=MY_EMAIL, password=MY_PASSWORD)
            for msg in messages:
                connection.send_message(msg)
    except smtplib.SMTPException:
        print("Email error. Check your login details.")
    except OSError:
        print("No internet connection. Email not sent.")
