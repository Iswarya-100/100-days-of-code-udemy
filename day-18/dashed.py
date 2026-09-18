import turtle

tim = turtle.Turtle()

# for _ in range(15):
#     tim.forward(10)
#     tim.penup()
#     tim.forward(10)
#     tim.pendown()

for _ in range(15):
    tim.pencolor("black")
    tim.forward(10)
    tim.pencolor("white")
    tim.forward(10)


screen = turtle.Screen()
screen.exitonclick()