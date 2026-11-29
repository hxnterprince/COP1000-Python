import csv
import matplotlib.pyplot as plt


def load_data(filename="data.csv"):
    """Reads records from a CSV file and returns them as a list of dictionaries."""
    data = []
    try:
        with open(filename, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                row["Hours_Played"] = int(row["Hours_Played"])
                row["Rating"] = float(row["Rating"])
                data.append(row)
        print(f"Successfully loaded {len(data)} records from {filename}.")
        return data
    except FileNotFoundError:
        print(f"Error: The file '{filename}' could not be found. Please make sure it is in the project folder.")
        return []
    except Exception as e:
        print(f"An unexpected error occurred while reading the file: {e}")
        return []


def display_data(data):
    """Displays each game record in a clean, readable format."""
    print("\n--- Video Game Library Data ---")
    for row in data:
        print(f"{row['Game']} ({row['Genre']}): {row['Hours_Played']} hrs | Rating: {row['Rating']}/10")


def analyze_data(data):
    """Calculates summary statistics and identifies key insights from the dataset."""
    total_games = len(data)
    total_hours = sum(row["Hours_Played"] for row in data)
    avg_hours = total_hours / total_games
    min_hours = min(row["Hours_Played"] for row in data)
    avg_rating = sum(row["Rating"] for row in data) / total_games

    most_played = max(data, key=lambda row: row["Hours_Played"])
    highest_rated = max(data, key=lambda row: row["Rating"])

    return {
        "total_games": total_games,
        "total_hours": total_hours,
        "avg_hours": avg_hours,
        "min_hours": min_hours,
        "avg_rating": avg_rating,
        "most_played_game": most_played["Game"],
        "most_played_hours": most_played["Hours_Played"],
        "highest_rated_game": highest_rated["Game"],
        "highest_rated_score": highest_rated["Rating"],
    }


def display_results(summary):
    """Displays the calculated summary statistics and key findings."""
    print("\n--- Data Summary ---")
    print(f"Number of Games: {summary['total_games']}")
    print(f"Total Hours Played: {summary['total_hours']} hrs")
    print(f"Average Hours Played: {summary['avg_hours']:.1f} hrs")
    print(f"Lowest Hours Played: {summary['min_hours']} hrs")
    print(f"Average Rating: {summary['avg_rating']:.2f} / 10")

    print("\n--- Key Insights ---")
    print(f"Most Played Game: {summary['most_played_game']} ({summary['most_played_hours']} hrs)")
    print(f"Highest Rated Game: {summary['highest_rated_game']} ({summary['highest_rated_score']}/10)")


def create_visualization(data, output_file="visualization.png"):
    """Creates and saves a horizontal bar chart of hours played per video game."""
    sorted_data = sorted(data, key=lambda row: row["Hours_Played"])
    games = [row["Game"] for row in sorted_data]
    hours = [row["Hours_Played"] for row in sorted_data]

    plt.figure(figsize=(10, 6))
    plt.barh(games, hours, color="steelblue")
    plt.title("Total Hours Played by Video Game", fontsize=14, fontweight="bold")
    plt.xlabel("Hours Played", fontsize=12)
    plt.ylabel("Video Game", fontsize=12)
    plt.grid(axis="x", linestyle="--", alpha=0.6)
    plt.tight_layout()

    plt.savefig(output_file)
    print(f"\nVisualization successfully saved as '{output_file}'.")


def main():
    """Main program execution flow."""
    games_data = load_data("data.csv")
    if not games_data:
        return

    display_data(games_data)
    summary = analyze_data(games_data)
    display_results(summary)
    create_visualization(games_data, "visualization.png")


if __name__ == "__main__":
    main()
