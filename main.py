from game_database import GameDataBase
from user_library import UserLibrary

databaseMain = GameDataBase()
databaseMain.load_csv("FINAL PROJECT/data/vgsales.csv")
######################################################################### SET TESTING
library = UserLibrary(databaseMain)

library.add_owned_game("Wii Sports", "Wii")
library.add_owned_game("Mario Kart Wii", "Wii")
library.add_favorite_game("Wii Sports", "Wii")
library.display_user_library()
library.display_favorites()