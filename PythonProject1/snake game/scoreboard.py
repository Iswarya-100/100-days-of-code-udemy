from turtle import Turtle

class ScoreBoard(Turtle):

    def __init__(self):
        self.score = 0
        super().__init__()
        self.color("white")
        self.hideturtle()
        self.penup()
        self.display_board()

    def game_over(self):
        self.goto(0, 0)
        self.write("Game Over", align="center", font=("Arial", 20, "normal"))

    def increase_score(self):
        self.score += 1
        self.clear()
        self.display_board()

    def display_board(self):
        self.goto(0, 270)
        self.write(f"Score Board : {self.score}", align="center", font=("Arial", 20, "normal"))