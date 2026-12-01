import json


class UserLibrary:
    # Using a set instead of a dictionary. It's useful because it stores unique elements and supports average O(1) membership checks, insertion, and removal (also can't have duplicates).
    def __init__(self, database):
        self.database = database
        self.owned_games = set()
        self.favorites = set()

    # Add an owned game to the set
    def add_owned_game(self, name, platform):
        key = (name, platform)
        result = self.database.search_game(name, platform)

        if result is None:
            print("Error: Cannot add game that doesn't exist")
        else:
            self.owned_games.add(key)

    # Add a favorite game to the set
    def add_favorite_game(self, name, platform):
        key = (name, platform)
        if key in self.owned_games:
            self.favorites.add(key)
        else:
            print("Error: Cannot add game to favorites since it's not owned")

    # Remove owned game (also deletes it from favorites if it's there). If it doesnt exist, print error message
    def remove_owned_game(self, name, platform):
        key = (name, platform)
        if key not in self.owned_games:
            print("Error: Cannot remove game that doesn't exist")
        else:
            self.owned_games.remove(key)
            self.favorites.discard(key)

    def remove_favorite_game(self, name, platform):
        key = (name, platform)
        if key not in self.favorites:
            print("Error: Cannot remove favorite game that doesn't exist")
        else:
            self.favorites.remove(key)

    # Needs to go through all. Time complexity: O(n)
    def display_user_library(self):
        for name, platform in self.owned_games:
            game = self.database.search_game(name, platform)

            if game is not None:
                game.display_info()
                print()

    # Same thing as display user library but it goes through all favorites. Time complexity: O(n)
    def display_favorites(self):
        for name, platform in self.favorites:
            game = self.database.search_game(name, platform)

            if game is not None:
                game.display_info()
                print()

    # Save the user's library in a JSON as an array
    def save_library(self, filepath):
        data = {
            "owned_games": list(self.owned_games),
            "favorites": list(self.favorites),
        }
        with open(filepath, "w", encoding="utf-8") as file:
            json.dump(data, file)

    # Load the user's library from the JSON
    def load_library(self, filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as file:
                data = json.load(file)
                # Prevention for data merging
                self.owned_games.clear()
                self.favorites.clear()
                
                for game in data["owned_games"]:
                    key = tuple(game)
                    self.add_owned_game(key[0], key[1])
                    
                for favgame in data["favorites"]:
                    key = tuple(favgame)
                    self.add_favorite_game(key[0], key[1])
        except FileNotFoundError:
                print("New library detected")