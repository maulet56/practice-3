class Scoreboard:
    def __init__(self):
        self.players = {}

    def add_points(self, name, points):
        if points < 0:
            points = 0
        current = self.players.get(name, 0)
        self.players[name] = current + points

    def top_players(self, limit=5):
        ranked = sorted(self.players.items(), key=lambda item: (-item[1], item[0]))
        return ranked[:limit]
