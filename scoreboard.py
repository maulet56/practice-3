class Scoreboard:
    def __init__(self):
        self.players = {}

    def add_points(self, name, points):
        safe_points = 0 if points < 0 else points
        self.players[name] = self.players.get(name, 0) + safe_points

    def top_players(self, limit=5):
        return sorted(self.players.items(), key=lambda item: (-item[1], item[0]))[:limit]
