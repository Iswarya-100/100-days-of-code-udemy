##################### Extra Hard Starting Project ######################
import pandas as pd
import datetime as dt
import smtplib

MY_EMAIL = "connect2iswarya@gmail.com"
MY_PASSWORD = "mikq hhdd sjzg efsk"

# 1. Update the birthdays.csv

# 2. Check if today matches a birthday in the birthdays.csv

bd_list = pd.read_csv("birthdays.csv")

now = dt.datetime.now()
tday = now.day
tmonth = now.month

op = bd_list[(bd_list["day"] == tday) & (bd_list["month"] == tmonth)]

# 3. If step 2 is true, pick a random letter from letter templates and replace the
# [NAME] with the person's actual name from birthdays.csv

if not op.empty:

    bname = op["name"].values[0]

    with open("./letter_templates/letter_1.txt") as file:
        txt = file.readlines()

    line1 = txt[0].replace("[NAME]", bname)
    txt[0] = line1
    msg = "".join(txt)

    # 4. Send the letter generated in step 3 to that person's email address.
    bemail = op["email"].values[0]

    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL, password=MY_PASSWORD)
        connection.sendmail(
            from_addr = MY_EMAIL,
            to_addrs = bemail,
            msg = f"Subject : HAPPY BIRTHDAY \n\n {msg}"
        )



