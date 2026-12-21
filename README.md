# Game Database

A terminal-based video game catalog and library management application developed in Python. The application allows users to browse, search, filter, and organize thousands of video games through a centralized interface.

Originally developed as an ENGR 221 final project, this application demonstrates the practical implementation of data structures, algorithms, object-oriented programming, and persistent data storage.

## Features

- Browse thousands of video games.
- Search games by partial title.
- Filter games by platform.
- Browse alphabetically with pagination.
- Manually add custom game records.
- Manage game ownership and personal libraries.
- Add and remove favorite games.
- Access Wikipedia searches for individual games.
- Customize startup preferences.
- Automatically save user data between sessions.

## Technologies and Technical Concepts

- Python 3
- Object-oriented programming (OOP)
- Dictionaries and hash-based lookups
- Sets and lists
- Searching and sorting algorithms
- JSON data persistence
- CSV data processing
- Terminal-based user interfaces
- Git version control

## Data Structures and Complexity

| Operation | Time Complexity |
|---|---|
| Exact game lookup | O(1) average |
| Game insertion | O(1) average |
| Game deletion | O(1) average |
| Partial title search | O(n) |
| Alphabetical sorting | O(n log n) worst case |
| Catalog storage | O(n) space |

The main catalog and custom game records utilize dictionaries keyed by game name and platform. Sets are used to manage owned and favorite games, while lists support browsing and displaying search results.

## Data Persistence

User preferences, custom games, owned games, and favorites are automatically saved using local JSON files. The original CSV dataset remains unchanged.

## Installation and Usage

### Requirements

- Python 3
- Git (if cloning the repository)
- No third-party Python packages required

### Installation

```bash
git clone https://github.com/moscovium-oss/Game-Database.git
cd Game-Database
```

### Running the Application

```bash
python main.py
```

Alternatively, on Windows:

```bash
py main.py
```

## Dataset

The application utilizes the Video Game Sales dataset provided by Gregory Smith on Kaggle.

[Video Game Sales Dataset](https://www.kaggle.com/datasets/gregorut/videogamesales)

## Limitations

- The supplied dataset contains historical video game records.
- Wikipedia search links are not verified article matches.
- The application currently uses a terminal-based interface rather than a graphical user interface.
- User data is stored locally.

## Project Background

Developed as a final project for ENGR 221 to demonstrate the practical application of data structures, algorithmic complexity, and object-oriented software design in a functional application.

## Video Demonstration:


https://github.com/user-attachments/assets/daaad76e-72d3-44fc-b132-529a700c5079

