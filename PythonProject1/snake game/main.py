from turtle import  Screen
import time

from snake import Snake
from food import Food
from scoreboard import ScoreBoard

screen = Screen()
screen.bgcolor("black")
screen.screensize(300, 300)
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = ScoreBoard()

screen.listen()

screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

game_on = True

while game_on:
    screen.update()
    snake.move()
    time.sleep(0.1)

    # check collisionn with wall
    if snake.head.xcor() > 360 or snake.head.xcor() < -360 or snake.head.ycor() > 300 or snake.head.ycor() < -300:
        scoreboard.game_over()
        game_on = False

    # check collision with food
    if snake.head.distance(food) < 10:
        food.move_food()
        scoreboard.increase_score()









screen.exitonclick()