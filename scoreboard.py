from turtle import Turtle

class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.high_score = 0
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(x=0, y=280)
        self.update_score()

    def update_score(self):
        self.clear()
        with open("high_score.txt", mode="r") as file:
            self.high_score = int(file.read())
        self.write(arg=f"Score: {self.score} Highest Score: {self.high_score}", move=False, align="center")

    def new_high_score(self):
        if self.score > self.high_score:
            with open("high_score.txt", mode="w") as file:
                file.write(str(self.score))
        self.score = 0
        self.update_score()

    def increase_score(self):
        self.score += 1


    # def game_over(self):
    #     self.goto(x=0, y=0)
    #     self.write(arg="Game Over" , move=False, align="center")
