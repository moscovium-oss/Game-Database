from game_database import GameDataBase
from user_library import UserLibrary
from game import Game

databaseMain = GameDataBase()
databaseMain.load_csv("FINAL PROJECT/data/vgsales.csv")
library = UserLibrary(databaseMain)
####################################### DO NOT TOUCH BEFORE
custom_game = Game("Elden Ring", "PC", 2022, "RPG", "Bandai Namco")
databaseMain.add_custom_game(custom_game)
databaseMain.save_custom_games("FINAL PROJECT/data/custom_games.json")