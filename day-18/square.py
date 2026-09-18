from turtle import Turtle, Screen

import time

tim = Turtle()

for _ in range(4):
    tim.right(90)
    tim.forward(100)

screen = Screen()
screen.exitonclick()