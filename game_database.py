from game import Game


class GameDataBase:
    def __init__(self):
        self.games = {}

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
