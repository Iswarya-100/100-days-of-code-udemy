import time
from turtle import Turtle, Screen

from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(600, 600)
screen.tracer(0)

game_on = True

player = Player()
cars = CarManager()
scoreboard = Scoreboard()

screen.listen()

screen.onkey(player.go_up, "Up")


while game_on:
    time.sleep(0.1)
    screen.update()

    cars.create_car()
    cars.move_car()

    # detect collision with car
    for car in cars.all_cars:
        if player.distance(car) < 20:
            scoreboard.game_over()
            game_on = False

    # detect collision with the upper wall
    if player.is_at_finish_line():
        player.go_to_start()
        cars.level_up()
        scoreboard.increase_level()
        scoreboard.update_scoreboard()



screen.exitonclick()