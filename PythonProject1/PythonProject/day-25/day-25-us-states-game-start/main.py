import turtle
import pandas as pd

from states import States

states = States()

crt = 0
screen_title = f"{crt} / 50 states correct"

screen = turtle.Screen()
screen.title("US-states game")
img = "blank_states_img.gif"
screen.addshape(img)

turtle.shape(img)

writer = turtle.Turtle()
writer.penup()
writer.hideturtle()

data = pd.read_csv("50_states.csv")

while True:
    ans_state = turtle.textinput(title=screen_title, prompt="Enter State Name : ").title()

    if (states.check_state(ans_state)):
        crt += 1
        writer.goto(states.get_corrs())
        writer.write(ans_state)


turtle.mainloop()


# from states import States
#
# states = States()
# print(states.check_state("Alaska"))