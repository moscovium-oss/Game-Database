from game_database import GameDataBase
from game import Game

databaseMain = GameDataBase()
databaseMain.load_csv("FINAL PROJECT/data/vgsales.csv")
result = databaseMain.search_game("Wii Sports", "Wii")
for game in databaseMain.games.values():
    if game.year == None:
        game.display_info()
        break