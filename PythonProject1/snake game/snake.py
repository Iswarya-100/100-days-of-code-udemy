from turtle import Turtle

POSITIONS = [(-20, 0), (0, 0), (20, 0)]

class Snake:

    def __init__(self):

        self.segments = []

        for position in POSITIONS:
            new_turtle = Turtle("square")
            new_turtle.color("white")
            new_turtle.penup()
            new_turtle.goto(position)
            self.segments.append(new_turtle)

        self.head = self.segments[0]

    def move(self):
        for seg_no in range(len(self.segments)-1, 0, -1):
            x_pos = self.segments[seg_no - 1].xcor()
            y_pos = self.segments[seg_no - 1].ycor()
            self.segments[seg_no].goto(x_pos, y_pos)

        self.head.forward(20)

    def up(self):
        if self.head.heading() != 270:
            self.head.setheading(90)

    def left(self):
        if self.head.heading() != 0:
            self.head.setheading(180)

    def down(self):
        if self.head.heading() != 90:
            self.head.setheading(270)

    def right(self):
        if self.head.heading() != 180:
            self.head.setheading(0)

