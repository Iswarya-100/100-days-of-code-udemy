from turtle import Turtle, Screen
import turtle
import random

tim = Turtle()

tim.width(2)
tim.speed("fast")

def get_colour():
    turtle.colormode(255)
    R = random.randrange(0, 255)
    G = random.randrange(0, 255)
    B = random.randrange(0, 255)

    return R, G, B

head = tim.heading()

i = 0

while head < 360:
    tim.color(get_colour())
    tim.circle(100)
    tim.setheading(tim.heading() + 10)
    head += 10

    i += 1







screen = Screen()
screen.exitonclick()