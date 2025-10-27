# Smashmouth Football - Object Oriented Assignment

# Define the Player class
class Player:
    def __init__(self, playerName, playerPosition):
        self.playerName = playerName
        self.playerPosition = playerPosition

    def __str__(self):
        return f"{self.playerName} - {self.playerPosition}"


# Define the NFLTeam class
class NFLTeam:
    def __init__(self, teamName, players=None):
        self.teamName = teamName
        if players is None:
            self.players = []
        else:
            self.players = players

    def add_player(self, player):
        self.players.append(player)

    def show_team(self):
        print(f"\nTeam Name: {self.teamName}")
        print("Players:")
        for player in self.players:
            print(f"  - {player}")


# Create players (test data)
player1 = Player("Joe Montana", "Quarterback")
player2 = Player("Barry Sanders", "Running Back")
player3 = Player("Jerry Rice", "Wide Receiver")
player4 = Player("Graham Gano", "Kicker")

# Add players to a list
playerList = [player1, player2, player3, player4]

# Create a team and assign the players
team = NFLTeam("Smashmouth Legends", playerList)

# Output to console
team.show_team()