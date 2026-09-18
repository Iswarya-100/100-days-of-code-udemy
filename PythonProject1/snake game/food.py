from turtle import Turtle
import random

class Food(Turtle):

    def __init__(self):
        super().__init__()
        self.color("green")
        self.shape("circle")
        self.penup()
        self.move_food()

    def move_food(self):
        x_cor = random.randint(a=-280, b=280)
        y_cor = random.randint(a=-280, b=280)
        self.goto(x_cor, y_cor)

