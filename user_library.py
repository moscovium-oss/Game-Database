class UserLibrary:
    # Using a set instead of a dictionary. It's useful because it stores unique elements and supports average O(1) membership checks, insertion, and removal.
    def __init__(self, database):
        self.database = database
        self.owned_games = set()
        self.favorites = set()

    # Add an owned game to the set
    def add_owned_game(self, name, platform):
        key = (name, platform)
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
