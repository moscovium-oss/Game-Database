# Context:
Final project for ENGR 221. This project is supposed to be a game catalog organizer meant to help people like me who play video games track and organize their games in an all-in-one terminal-based application. There are thousands of games thanks to the Kaggle dataset that was used to make this, and other features too, like manually adding games, and more.

# Goal:
The goal of this was to demonstrate the different types of data structures that I encountered and learned in my ENGR 221 class and how I applied them to this final project of mine. It also shows the significance of OOP (Object Oriented Programming) and how it can be useful to large projects in how you can do different types of operations and functions on certain objects within classes.
## Running
Extract the ZIP, open a terminal in FINAL PROJECT, and run `python main.py` (or `py main.py` on Windows). Python 3 is required; no third-party packages are needed. Paths are resolved relative to main.py.

## Features
All Games supports partial title search, platform filtering, alphabetical pages, and custom records. Select a numbered result to manage ownership, favorites, or open a Wikipedia search. My Library and Favorites offer browsing and searching. Settings remembers the startup view. Changes are saved automatically in data/*.json; the original CSV is preserved. The supplied sample library and custom game are retained.

## Data structures
The main catalog and custom records use dictionaries keyed by (name, platform); exact lookup, insertion and deletion are average O(1). Owned and favorite keys use sets. Partial search scans records in O(n); alphabetical sorting is O(n log n) worst case. Browsing builds a list of results. Storage is O(n) for the catalog plus user collections.

Dataset: Gregory Smith, Video Game Sales, Kaggle: https://www.kaggle.com/datasets/gregorut/videogamesales

Limitations: historical dataset, Wikipedia search links are not verified article matches, no GUI. JSON files are local to this installation. Back up your data files before editing them manually.
