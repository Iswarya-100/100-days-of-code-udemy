# triangle to decagon
#
# random color, side 100
import random
import turtle
from turtle import Turtle, Screen

def get_colour():
    turtle.colormode(255)

    R = random.randrange(0, 255)
    G = random.randrange(0, 255)
    B = random.randrange(0, 255)

    return R, G, B

tim = Turtle()
length = 100
tim.width(2)

for i in range(3, 11):
    sides = i
    tim.pencolor(get_colour())
    for _ in range(sides):
        tim.forward(length)
        tim.right(360//sides)



screen = Screen()
screen.exitonclick()