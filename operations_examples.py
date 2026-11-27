from game import Game
from game_database import GameDataBase

# Make 2 example games
testobject = Game("Minecraft", "PC", 2000, "sandbox", "mojang")
testobject2 = Game("Terraria", "Mobile", 2011, "sandbox", "relogic")

# Empty dictionary
database = GameDataBase()

# Add game example
database.add_game(testobject)
database.add_game(testobject2)

# Traverse game example
database.traverse_games()

# Delete game example (MUST MATCH EXACTLY)
database.delete_game("Minecraft", "PC")
print(database.games)

# Search operation example (doesn't exist since there is no such game)
result = database.search_game("Roblox", "Variable")
print(result)

