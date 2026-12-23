class Scoreboard:
    def __init__(self):
        self.players = {}

    def add_points(self, name, points):
        if not name or not name.strip():
            raise ValueError("Player name is required")
        current = self.players.get(name, 0)
        self.players[name] = current + points

    def top_players(self, limit=5):
        return sorted(self.players.items(), key=lambda item: item[1], reverse=True)[:limit]
