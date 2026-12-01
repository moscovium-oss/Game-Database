from game_database import GameDataBase
from user_library import UserLibrary

databaseMain = GameDataBase()
databaseMain.load_csv("FINAL PROJECT/data/vgsales.csv")
library = UserLibrary(databaseMain)
####################################### DO NOT TOUCH BEFORE
library.load_library("FINAL PROJECT/data/library.json")
library.display_user_library()
library.display_favorites()