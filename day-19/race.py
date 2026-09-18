from turtle import Turtle, Screen
import random


screen = Screen()

screen.setup(500, 400)
user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will will the race ? Enter a color: ")
is_race_on = True
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
turtles = []

x_idx = -230
y_idx = -100

for turtle_index in range(0, 5):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[turtle_index])
    new_turtle.penup()
    new_turtle.goto(x=x_idx, y=y_idx)
    turtles.append(new_turtle)
    y_idx += 50

while is_race_on:
    for turtle in turtles:
        if turtle.xcor() > 230:
            is_race_on = False
            winner = (turtle.color()[0])
            if winner == user_bet:
                print(f"You've won the race!. The winner is {winner}")
            else:
                print(f"You've lost the race!. The winner is {winner}")
        dist = random.randint(0, 10)
        turtle.forward(dist)

screen.exitonclick()