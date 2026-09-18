from turtle import Screen
import time

from paddle import Paddle
from ball import Ball

import scoreboard
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width = 800, height = 600)
screen.bgcolor("black")
screen.title("pong game")
screen.tracer(0)


screen.listen()

right_paddle = Paddle((350, 0))
left_paddle = Paddle((-350, 0))

ball = Ball()
scoreboard = Scoreboard()


screen.onkey(fun = right_paddle.go_up, key = "Up")
screen.onkey(fun = right_paddle.go_down, key = "Down")

screen.onkey(fun = left_paddle.go_up, key = "w")
screen.onkey(fun = left_paddle.go_down, key = "s")

game_on = True

while game_on:
    time.sleep(ball.ball_speed)
    screen.update()
    ball.move()

    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    if ball.distance(right_paddle) < 50 and ball.xcor() > 320 or ball.distance(left_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()

    if ball.xcor() > 380 :
        ball.refresh()
        scoreboard.l_point()


    if ball.xcor() < -380:
        ball.refresh()
        scoreboard.r_point()


screen.exitonclick()

