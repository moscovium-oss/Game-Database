from game import Game
from game_database import GameDataBase

testobject = Game("Minecraft", "PC", 2000, "sandbox", "mojang")
testobject.display_info()

database = GameDataBase()
database.add_game(testobject)
print(database.games)
print(database.games[("Minecraft", "PC")].name)

result = database.search_game("Minecraft", "PC")
if result == None:
    print("Game not found")
else:
    result.display_info()
database.delete_game("Minecraft", "PC")
print(database.games)
