from game_database import GameDataBase
from user_library import UserLibrary
from game import Game
import miscellaneous_helpers

databaseMain = GameDataBase()
databaseMain.load_csv("FINAL PROJECT/data/vgsales.csv")
databaseMain.load_custom_games("FINAL PROJECT/data/custom_games.json")
library = UserLibrary(databaseMain)
library.load_library("FINAL PROJECT/data/library.json")
miscellaneous_helpers.main_startup()