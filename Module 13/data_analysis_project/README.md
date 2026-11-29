# Video Game Library Data Analysis and Visualization

# Description
This project analyzes a dataset of 10 popular video games, including their genres, total hours played, and user ratings. I selected video game data because it provides clear numeric metrics (`Hours_Played` and `Rating`) that make it easy to compare playtime habits against critical reception. The Python program reads the CSV file, prints all records cleanly, calculates summary statistics, identifies standout games, and generates a bar chart saved as `visualization.png`.

# Dataset
The dataset is stored in `data.csv` and contains 10 records with the following fields:
- **Game**: The title of the video game (text).
- **Genre**: The primary category or style of the game, such as RPG or Simulation (text).
- **Hours_Played**: Total hours spent playing the game (integer).
- **Rating**: Overall review score on a 1.0 to 10.0 scale (float).

# Analysis
The program calculates five summary values across the dataset:
- **Record Count**: Total number of games in the library (10).
- **Total Hours Played**: Sum of all playtime hours across all games (1,071 hours).
- **Average Hours Played**: Mean playtime per game (107.1 hours).
- **Minimum Hours Played**: Lowest playtime recorded in the dataset (24 hours).
- **Average Rating**: Mean review score across all games (9.38 / 10).

Additionally, the program dynamically identifies two key insights: the Most Played Game (*Stardew Valley* at 210 hours) and the Highest Rated Game (*Baldur's Gate 3* at 9.8/10).

# Visualization
The chart (`visualization.png`) is a horizontal bar chart showing total hours played for each video game, sorted from lowest to highest. A horizontal bar chart was chosen so that longer video game titles remain readable along the vertical axis while allowing easy visual comparison of playtime lengths.

# How to Run the Program
1. Ensure Python 3 and `matplotlib` (`pip install matplotlib`) are installed.
2. Make sure `main.py` and `data.csv` are located in the same `data_analysis_project` directory.
3. Open a terminal or command prompt inside the `data_analysis_project` directory and run:
   ```bash
   python main.py
   ```

# Python Concepts Used
- File I/O & CSV Processing: Used `with open()` and `csv.DictReader` to safely read structured data from `data.csv`.
- Collections (Lists & Dictionaries): Stored dataset records as a list of dictionaries and returned calculated metrics in a summary dictionary.
- Functions: Modularized the program into dedicated functions (`load_data`, `display_data`, `analyze_data`, `display_results`, `create_visualization`, and `main`).
- Exception Handling: Used `try...except FileNotFoundError` to prevent crashes if `data.csv` is missing.
- Data Visualization: Used `matplotlib.pyplot` to build, label, and export a formatted horizontal bar chart.
