from game_database import GameDataBase
from user_library import UserLibrary

databaseMain = GameDataBase()
databaseMain.load_csv("FINAL PROJECT/data/vgsales.csv")
result = databaseMain.search_game("Wii Sports", "Wii")
for game in databaseMain.games.values():
    if game.year == None:
        game.display_info()
        break
######################################################################### SET TESTING
library = UserLibrary(databaseMain)

library.add_owned_game("Minecraft", "PC")
library.add_favorite_game("Minecraft", "PC")

library.remove_favorite_game("Minecraft", "PC")

print(library.owned_games)
print(library.favorites)
