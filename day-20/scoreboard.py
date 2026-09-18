from turtle import Turtle

ALLIGNMENT = "center"
FONT = ("Ariel", 24, "normal")

class ScoreBoard(Turtle):
    
    def __init__(self):
        super().__init__()
        self.score = 0
        self.high_score = int(self.get_highscore())
        self.color("white")
        self.penup()
        self.goto(0, 270)
        self.update_scoreboard()
        self.hideturtle()

    def update_scoreboard(self):
        self.clear()
        self.write(f"score: {self.score} high score: {self.high_score} ", align=ALLIGNMENT, font=FONT)

    def increase_score(self):
        self.score += 1
        self.update_scoreboard()

    def get_highscore(self):
        with open("data.txt") as file:
            high_score = file.read()

        return high_score

    def set_highscore(self):
        with open("data.txt", "w") as file:
            file.write(str(self.high_score))

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            self.set_highscore()
        self.score = 0
        self.update_scoreboard()





    # def game_over(self):
    #     self.goto(0, 0)
    #     self.write("Game Over", align=ALLIGNMENT, font=FONT)

