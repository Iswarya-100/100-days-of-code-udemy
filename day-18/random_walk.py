import random
from turtle import Turtle, Screen
import turtle

def get_colour():
    turtle.colormode(255)
    R = random.randrange(0, 255)
    G = random.randrange(0, 255)
    B = random.randrange(0, 255)

    return R, G, B

directions = [0, 90, 180, 270]

tim = Turtle()
tim.width(5)
tim.speed("fast")


for _ in range(200):
    tim.pencolor(get_colour())
    tim.forward(30)
    tim.setheading(random.choice(directions))




screen = Screen()
screen.exitonclick()