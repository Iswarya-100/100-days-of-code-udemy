from email.mime import text
from tkinter import *
import pandas as pd
import random

data = pd.read_csv("./data/french_words.csv")
print(data.iloc[1].values)

meanings = {}

for i in range(1, 100):
    french = data.iloc[i].values[0]
    english = data.iloc[i].values[1]
    meanings[french] = english

def change():
    canvas.itemconfig(title_id, text="French")
    canvas.itemconfig(word_id, text=random.choice(french_words))

def find_english_equalent(french_word):
    return meanings[french_word]

def flip_card():
    canvas.itemconfig(title_id, text="English")
    french_word = canvas.itemcget(word_id, "text")
    english_word = find_english_equalent(french_word)
    canvas.itemconfig(word_id, text=english_word)
    print(meanings)


french_words = list(data["French"].values)

BACKGROUND_COLOR = "#B1DDC6"

window = Tk()
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)
window.after(3000, flip_card)

canvas = Canvas(width=800, height=526)

card_front_img = PhotoImage(file="./images/card_front.png")
card_back_img = PhotoImage(file="./images/card_back.png")

canvas.create_image( (400, 263),image=card_front_img)
title_id = canvas.create_text(400, 150, text="Title", font=("Ariel", 40, "italic"))
word_id = canvas.create_text(400, 263, text="word", font=("Ariel", 60, "bold"))
canvas.grid(row=0, column=0, columnspan=2)
canvas.config(bg=BACKGROUND_COLOR, highlightthickness=0)

cross_image = PhotoImage(file="./images/wrong.png")
tick_image = PhotoImage(file="./images/right.png")



unknown_button = Button(image=cross_image, highlightthickness=0, command=change)
unknown_button.grid(row=1, column=0)

known_button = Button(image=tick_image, highlightthickness=0, command=change)
known_button.grid(row=1, column=1)




window.mainloop()