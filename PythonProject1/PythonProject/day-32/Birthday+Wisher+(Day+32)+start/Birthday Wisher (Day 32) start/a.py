import smtplib

my_email = "connect2iswarya@gmail.com"
password = "mikq hhdd sjzg efsk"

connection = smtplib.SMTP("smtp.gmail.com", 587)
connection.starttls()
connection.login(user=my_email, password=password)
connection.sendmail(from_addr=my_email, to_addrs="iswarya01032007@gmail.com", msg="Hello")
connection.close()