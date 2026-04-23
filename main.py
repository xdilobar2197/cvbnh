# cvbnh


class GamePlayer:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def result(self):
        return f"{self.name} yutdi" if self.score > 50 else f"{self.name} yutqazdi"

