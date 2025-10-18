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
        self._save_high_score()
        self.update_score()

    def update_score(self) -> None:
        self.clear()
        self.write(arg=f"Score: {self._counter} High Score: {self._high_counter}", align=ALIGNMENT, font=FONT)

    def add_counter(self) -> None:
        self._counter += 1
        self.update_score()

    def reset(self):
        if self._counter > self._high_counter:
            self._high_counter = self._counter

            with open("data.txt", mode="w") as file:
                file.write(str(self._high_counter))

        self._counter = 0
        self._save_high_score()
        self.update_score()

    def _save_high_score(self) -> None:
        with open("data.txt", mode="r") as file:
            content = file.read()
            self._high_counter = int(content)
