# w - forwards, s - backwords, a - counter clockwise, d - clockwise, c - clear drawing

from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()


def move_forward():
    tim.forward(20)

def move_backwards():
    tim.backward(20)

def move_counterclockwise():
    tim.right(10)

def move_clockwise():
    tim.left(10)

def clear_turtle_window():
    tim.reset()

screen.listen()
screen.onkey(key="w", fun=move_forward)
screen.onkey(key="s", fun=move_backwards)
screen.onkey(key="a", fun=move_counterclockwise)
screen.onkey(key="d", fun=move_clockwise)
screen.onkey(key="c", fun=clear_turtle_window)

screen.exitonclick()