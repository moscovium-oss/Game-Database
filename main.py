from pathlib import Path
import json
from game_database import GameDataBase
from user_library import UserLibrary
import miscellaneous_helpers as helpers

DATA = Path(__file__).resolve().parent / 'data'


def main(data_dir=DATA):
    databaseMain = GameDataBase()
    databaseMain.load_csv(data_dir / 'vgsales.csv')
    databaseMain.load_custom_games(data_dir / 'custom_games.json')
    library = UserLibrary(databaseMain)
    library.load_library(data_dir / 'library.json')
    settings_path = data_dir / 'settings.json'
    startup = 'main'
    try:
        with settings_path.open(encoding='utf-8') as file:
            startup = json.load(file).get('startup', 'main')
    except FileNotFoundError:
        pass

    def save():
        databaseMain.save_custom_games(data_dir / 'custom_games.json')
        library.save_library(data_dir / 'library.json')

    def catalog():
        while True:
            choice = helpers.all_games()
            if choice == '1':
                helpers.search(databaseMain, library, save)
            elif choice == '2':
                helpers.browse(databaseMain.games.values(), databaseMain, library, save)
            elif choice == '3':
                helpers.add_custom(databaseMain, save)
            elif choice == '4':
                helpers.delete_custom(databaseMain, library, save)
            elif choice == '5':
                return
            else:
                print('Invalid choice.')

    def collection(favorites=False):
        keys = library.favorites if favorites else library.owned_games
        while True:
            choice = helpers.menu('FAVORITES' if favorites else 'MY LIBRARY', ['Browse games', 'Search games', 'Return to Main Menu'])
            if choice == '1':
                helpers.browse(databaseMain.find_games(keys=keys), databaseMain, library, save)
            elif choice == '2':
                helpers.search(databaseMain, library, save, keys)
            elif choice == '3':
                return
            else:
                print('Invalid choice.')

    try:
        if startup == 'catalog':
            catalog()
        elif startup == 'library':
            collection()
        while True:
            choice = helpers.main_startup()
            if choice == '1':
                catalog()
            elif choice == '2':
                collection()
            elif choice == '3':
                collection(True)
            elif choice == '4':
                selection = helpers.menu('SETTINGS | Startup: ' + startup, ['Main Menu', 'All Games', 'My Library', 'Back'])
                if selection in ('1', '2', '3'):
                    startup = {'1': 'main', '2': 'catalog', '3': 'library'}[selection]
                    with settings_path.open('w', encoding='utf-8') as file:
                        json.dump({'startup': startup}, file, indent=4)
                    print('Preference saved.')
            elif choice == '5':
                save()
                print('Library saved. Goodbye!')
                return
            else:
                print('Invalid choice.')
    except (KeyboardInterrupt, EOFError):
        print('\nExiting.')
        save()


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f'Unable to complete operation: {error}. Check your data files.')
