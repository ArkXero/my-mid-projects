class soccer_player:
    def __init__(self, club: str, number: int, pos: str, country: str) -> None:
        self.club = club
        self.number = number
        self.pos = pos
        self.country = country

ronaldo = soccer_player("Madrid", 7, "Striker", "Portugal")
messi = soccer_player("Barcelona", 10, "Right Wing", "Argentina")

print(ronaldo.club)
print(ronaldo.number)
print(ronaldo.pos)
print(ronaldo.country)