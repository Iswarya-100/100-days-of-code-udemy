from tkinter import *
from tkinter import messagebox
import pyperclip
import json
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
#Password Generator Project
import random

from pandas.core import col


def generate_password():

    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)


    password_letters = [random.choice(letters) for _ in range(nr_letters)]
    password_symbols = [random.choice(symbols) for _  in range(nr_symbols)]
    password_numbers = [random.choice(numbers) for _ in range(nr_numbers)]

    password_list = password_letters + password_symbols + password_numbers

    random.shuffle(password_list)

    password = "".join(password_list)

    password_entry.insert(0, password)

    pyperclip.copy(password)


# ---------------------------- SAVE PASSWORD ------------------------------- #
def add_details():

    website_name = website_entry.get()
    user_name = uname_entry.get()
    password = password_entry.get()

    new_data = {
        website_name : {
            "email" : user_name,
            "password" : password
        }
    }

    if not website_name or not password:
        messagebox.showinfo(title="oops", message="Hey please don't leave any of the fields empty")
    else:
        is_ok = messagebox.askokcancel(title=website_name, message=f"These are the details you entered \n Email : {user_name} \n Password : {password} \n Is it ok to save ? ")

        if is_ok:
            try:
                with open("data.json", "r") as file:
                    data = json.load(file)
                    data.update(new_data)
            except FileNotFoundError:
                with open("data.json", "w") as file:
                    json.dump(new_data, file, indent=4)
            else:
                with open("data.json", "w") as file:
                    json.dump(data, file, indent=4)
            finally:
                website_entry.delete(0, END)
                password_entry.delete(0, END)

def find_password():
    with open("data.json", "r") as file:
        data = json.load(file)

    user_entry = website_entry.get()

    try:
        email = data[user_entry]["email"]
        password = data[user_entry]["password"]
        title = user_entry
        msg = f"Email : {email} \n Password : {password}"
    except KeyError:
        title = "Error"
        msg = "no data found"
    finally:
        messagebox.showinfo(title=title, message=msg)

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=20, pady=20)


logo_image = PhotoImage(file="logo.png")

canvas = Canvas(height=200, width=200)
canvas.create_image(100, 100, image=logo_image)
canvas.grid(row=0, column=1)

website_label = Label(text="Website: ")
website_label.grid(row=1, column=0)

website_entry = Entry(width=55)
website_entry.grid(row=1, column=1, columnspan=2)
website_entry.focus()


uname_label = Label(text="Email/Username: ")
uname_label.grid(row=2, column=0)

uname_entry = Entry(width=55)
uname_entry.grid(row=2, column=1, columnspan=2)
uname_entry.insert(0, "iswarya@gmail.com")


password_label = Label(text="Password: ")
password_label.grid(row=3, column=0)

password_entry = Entry(width=35)
password_entry.grid(row=3, column=1)


generate_password_button = Button(text="Generate Password", command=generate_password)
generate_password_button.grid(row=3, column=2)


add_button = Button(text="Add", width=36, command=add_details)
add_button.grid(row=4, column=1, columnspan=2)

search_button = Button(text="search", width=18, command=find_password)
search_button.grid(row=1, column=2)

window.mainloop()