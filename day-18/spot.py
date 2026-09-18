# import colorgram
#
# colours = colorgram.extract("img_1.png", 12)
# print(colours)
#
# rgb_colours = []
#
# for colour in colours:
#     r = colour.rgb.r
#     g = colour.rgb.g
#     b = colour.rgb.b
#     new_colour = (r, g, b)
#     rgb_colours.append(new_colour)
#
# print(rgb_colours)



# 10 by 10, dot size 20, 50 spaced apart

import random
import turtle
from turtle import Turtle, Screen
dot_width = 1

def get_colour():
    turtle.colormode(255)

    R = random.randrange(0, 255)
    G = random.randrange(0, 255)
    B = random.randrange(0, 255)

    return R, G, B

def draw_line():
    for _ in range(10):
        tim.pendown()
        tim.dot(20, get_colour())
        tim.penup()
        tim.forward(50)



colour_list = [ (194, 177, 158), (226, 217, 101), (202, 136, 159), (104, 163, 199),
                (186, 5, 39), (16, 110, 146), (8, 24, 64), (147, 177, 132), (187, 179, 17),
                (204, 76, 139), (193, 40, 120)]

tim = Turtle()
tim.hideturtle()
tim.width(20)
tim.penup()
tim.setpos(-500, -300)
tim.pendown()

for _ in range(10):
    draw_line()
    tim.penup()
    tim.left(90)
    tim.forward(50)
    tim.left(90)
    tim.forward(500)
    tim.right(180)







screen = Screen()
screen.exitonclick()

# tim.pendown()
#         tim.color(get_colour())
#         tim.forward(dot_width)
#         tim.penup()
#         tim.forward(50)
