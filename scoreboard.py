class Scoreboard:
    def __init__(self):
        self.players = {}

    def add_points(self, name, points):
        self.players[name] = self.players.get(name, 0) + max(0, points)

    def top_players(self, limit=5):
        return sorted(self.players.items(), key=lambda item: item[1], reverse=True)[:limit]
