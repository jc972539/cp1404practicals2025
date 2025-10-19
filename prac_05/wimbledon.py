"""
Wimbledon
Estimate: 1hr 20 minutes
Actual: 1hr 45 minutes
"""

import csv

FILENAME = "wimbledon.csv"


def main():
    """Print wimbledon champions, their respective number of wins, and their country without repetition."""
    name_to_wins = {}
    countries = set()
    with open(FILENAME, "r", encoding="utf-8-sig") as in_file:
        file_contents = read_csv_file(in_file)
        next(file_contents)
        for row in file_contents:
            countries.add(row[1])
            if row[2] in name_to_wins:
                name_to_wins[row[2]] += 1
            else:
                name_to_wins.update({row[2]: 1})
    print_wimbledon_champions(name_to_wins)
    print()
    print_sorted_countries(countries)


def read_csv_file(in_file):
    """Read the contents of .csv file."""
    return csv.reader(in_file)


def print_wimbledon_champions(name_to_wins):
    """Print the wimbledon champions and respective number of wins."""
    print("Wimbledon Champions:")
    for key, value in name_to_wins.items():
        print(key, value)


def print_sorted_countries(countries):
    """Print the countries each wimbledon champion is from."""
    print(f"These {len(countries)} countries have won Wimbledon:")
    print(", ".join(sorted(countries)))


main()
