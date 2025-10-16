from turtle import Turtle


ALIGNMENT = "center"
FONT = ("Arial", 16, "normal")


class Score(Turtle):
    def __init__(self) -> None:
        super().__init__()
        self._counter: int = 0
        self._high_counter: int = 0
        self.hideturtle()
        self.penup()
        self.goto(0, 270)
        self.color("white")
        self.update_score()


    def update_score(self) -> None:
        self.write(arg=f"Score: {self._counter}", align=ALIGNMENT, font=FONT)


    def add_counter(self) -> None:
        self._counter += 1
        self.clear()
        self.update_score()

    def reset(self):
        if self._counter > self._high_counter:
            self._high_counter = self._counter

        self._counter = 0

    # def game_over(self) -> None:
    #     self.goto(0, 0)
    #     self.write(arg="Game Over", align=ALIGNMENT, font=FONT)
