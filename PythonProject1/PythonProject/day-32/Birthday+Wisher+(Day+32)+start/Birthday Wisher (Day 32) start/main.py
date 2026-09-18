import datetime as dt
import random
import smtplib

from urllib3.util import connection

MY_EMAIL = "connect2iswarya@gmail.com"
MY_PASSWORD = "mikq hhdd sjzg efsk"

def send_email(msg):
    connection = smtplib.SMTP("smtp.gmail.com", 587)
    connection.starttls()
    connection.login(user=MY_EMAIL, password=MY_PASSWORD)
    msg = f"Subject:Motivational Quote For Today \n {msg}"
    connection.sendmail(from_addr=MY_EMAIL, to_addrs="iswarya01032007@gmail.com",msg=msg)
    connection.close()

now = dt.datetime.now()
week_day = now.weekday()

day = 3

if day == week_day:
    with open("quotes.txt") as file:
        quotes = file.readlines()
    msg = random.choice(quotes)
    send_email(msg)

