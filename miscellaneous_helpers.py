import webbrowser
from urllib.parse import urlencode
from game import Game


def menu(title, options):
    print('\n' + '=' * 40)
    print(title)
    print('=' * 40)
    for i, option in enumerate(options, 1):
        print(f'{i}. {option}')
    return input('Enter your choice: ').strip()


def main_startup():
    return menu('VIDEO GAME DATABASE', ['All Games', 'My Library', 'Favorites', 'Settings', 'Exit'])


def all_games():
    return menu('ALL GAMES', ['Search for a Game', 'Browse All Games', 'Add a Custom Game', 'Delete a Custom Game', 'Return to Main Menu'])


def pause():
    input('\nPress Enter to continue...')


def browse(games, database, library, save):
    games = sorted(games, key=lambda g: (g.name.casefold(), g.platform.casefold()))
    if not games:
        print('No games found.')
        pause()
        return
    page = 0
    size = 15
    while True:
        start = page * size
        print(f'\nPage {page+1}/{(len(games)+size-1)//size} | {len(games)} games')
        for i, game in enumerate(games[start:start+size], 1):
            print(f'{i}. {game.name} ({game.platform})')
        choice = input('Number to view | N next | P previous | B back: ').strip().lower()
        if choice == 'b':
            return
        if choice == 'n' and start+size < len(games):
            page += 1
        elif choice == 'p' and page > 0:
            page -= 1
        elif choice.isdigit() and 1 <= int(choice) <= len(games[start:start+size]):
            game = games[start+int(choice)-1]
            if database.search_game(game.name, game.platform) is not None:
                game_actions(game, library, save)
                return
        else:
            print('Invalid choice or page boundary.')


def game_actions(game, library, save):
    key = (game.name, game.platform)
    while True:
        game.display_info()
        print('Owned:', key in library.owned_games, '| Favorite:', key in library.favorites)
        choice = menu('GAME ACTIONS', ['Add to My Library', 'Remove from My Library', 'Add to Favorites', 'Remove from Favorites', 'Search Wikipedia', 'Back'])
        if choice == '1':
            library.add_owned_game(*key)
        elif choice == '2':
            library.remove_owned_game(*key)
        elif choice == '3':
            library.add_favorite_game(*key)
        elif choice == '4':
            library.remove_favorite_game(*key)
        elif choice == '5':
            url = 'https://en.wikipedia.org/w/index.php?' + urlencode({'search': game.name + ' video game'})
            print(url)
            webbrowser.open(url)
            continue
        elif choice == '6':
            return
        else:
            print('Invalid choice.')
            continue
        save()


def search(database, library, save, keys=None):
    title = input('Enter full or partial game name: ').strip()
    if not title:
        print('Enter a game name.')
        return
    platform = input('Platform (Enter for all): ').strip()
    browse(database.find_games(title, platform, keys), database, library, save)


def add_custom(database, save):
    name = input('Game name: ').strip()
    platform = input('Platform: ').strip()
    if not name or not platform:
        print('Name and platform are required.')
        return
    raw = input('Release year (Enter if unknown): ').strip()
    try:
        year = int(raw) if raw else None
        if year is not None and not 1 <= year <= 9999:
            raise ValueError
    except ValueError:
        print('Invalid release year.')
        return
    genre = input('Genre: ').strip() or 'Unknown'
    publisher = input('Publisher: ').strip() or 'Unknown'
    if database.find_exact(name, platform) is not None:
        print('Error: Game already exists')
        return
    database.add_custom_game(Game(name, platform, year, genre, publisher))
    save()
    print('Custom game added.')


def delete_custom(database, library, save):
    name = input('Game name: ').strip()
    platform = input('Platform: ').strip()
    game = database.find_exact(name, platform)
    if game is None or (game.name, game.platform) not in database.custom_games:
        print('Error: Game does not exist or is not a custom game')
        return
    key = (game.name, game.platform)
    if input(f'Delete {game.name} ({game.platform})? [y/N]: ').strip().lower() != 'y':
        return
    if database.delete_custom_game(*key):
        if key in library.owned_games:
            library.remove_owned_game(*key)
        save()
        print('Custom game deleted.')
