class Game:
    # Initialize the constructor with the following attributes
    def __init__(self, name, platform, year, genre, publisher):
        self.name = name
        self.platform = platform
        self.year = year
        self.genre = genre
        self.publisher = publisher

    # Display info helper function so I don't have to type it out every time
    def display_info(self):
        print(self.name)
        print(self.platform)
        print(self.year)
        print(self.genre)
        print(self.publisher)

    # Reusable method to convert to dictionary
    def convert_to_dict(self):
        return {
            "name": self.name,
            "platform": self.platform,
            "year": self.year,
            "genre": self.genre,
            "publisher": self.publisher,
        }
