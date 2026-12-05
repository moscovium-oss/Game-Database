from game import Game
import csv
import json


class GameDataBase:
    def __init__(self):
        self.games = {}
        self.custom_games = {}

    # Add game method (insert operation)
    # Time complexity: O(1)
    def add_game(self, game):
        key = (game.name, game.platform)
        self.games[key] = game

    # Search for game method (search operation)
    # Time complexity: O(1)
    def search_game(self, name, platform):
        key = (name, platform)

        # If the key is in the games list, return it. Otherwise it doesn't exist
        if key in self.games:
            return self.games[key]
        else:
            return None

    # Delete a game method (delete operation)
    # Time complexity: O(1)
    def delete_game(self, name, platform):
        key = (name, platform)
        if key in self.games:
            del self.games[key]
            return True
        else:
            return False

    # Traverse the entries
    # Time complexity: O(n) (traversing for all n entries)
    def traverse_games(self):
        for game in self.games.values():
            game.display_info()
            print()

    # Reads the CSV file and converts each row into a dictionary using the column names as keys.
    def load_csv(self, filepath):
        with open(filepath, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            # Get the headers at the top and copy the matching key
            for row in reader:
                # If the year of a game has N/A (which some do) convert to value none
                if row["Year"] == "N/A":
                    year = None
                else:
                    year = int(float(row["Year"]))

                game = Game(
                    row["Name"],
                    row["Platform"],
                    year,
                    row["Genre"],
                    row["Publisher"],
                )
                # This will add it to our hash table
                self.add_game(game)

    def add_custom_game(self, game):  # Add a custom game. Avg time complexity: O(1)
        key = (game.name, game.platform)

        if key in self.games:
            print("Error: Game already exists")

        else:
            self.add_game(game)
            self.custom_games[key] = game

    # Delete a custom game. First checks if it exists in custom_games. Time complexity: O(1)
    def delete_custom_game(self, name, platform):
        key = (name, platform)

        if key not in self.custom_games:
            print("Error: Game does not exist or is not a custom game")
            return False

        else:
            self.delete_game(name, platform)
            del self.custom_games[key]
            return True

    def save_custom_games(self, filepath):
        data = []

        for game in self.custom_games.values():
            game_dict = game.convert_to_dict()
            data.append(game_dict)

        with open(filepath, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load_custom_games(self, filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as file:
                data = json.load(file)

                for record in data:
                    game = Game(
                        record["name"],
                        record["platform"],
                        record["year"],
                        record["genre"],
                        record["publisher"],
                    )
                    self.add_custom_game(game)

        except FileNotFoundError:
            print("No custom games detected")

    # Case-insensitive exact lookup for interactive input; O(n) fallback.
    def find_exact(self, name, platform):
        result = self.search_game(name, platform)
        if result is not None:
            return result
        for game in self.games.values():
            if (
                game.name.casefold() == name.casefold()
                and game.platform.casefold() == platform.casefold()
            ):
                return game
        return None

    # Partial title search: O(n), or O(k) for a personal collection of k keys.
    def find_games(self, title="", platform="", keys=None):
        source = (
            self.games.values()
            if keys is None
            else (self.games.get(key) for key in keys)
        )
        return [
            game
            for game in source
            if game is not None
            and title.casefold() in game.name.casefold()
            and (not platform or platform.casefold() == game.platform.casefold())
        ]
