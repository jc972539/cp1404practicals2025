"""
Wimbledon
Estimate: 1hr 20 minutes
Actual: 1hr 45 minutes
"""

import csv

FILENAME = "wimbledon.csv"


def main():
    """Print wimbledon champions, how many times they have won,
    and the countries of the champions in alphabetical order."""
    name_to_wins = {}
    countries = set()
    with open(FILENAME, "r", encoding="utf-8-sig") as in_file:
        file_contents = return_csv_file(in_file)
        next(file_contents)
        for row in file_contents:
            countries.add(row[1])
            if row[2] in name_to_wins:
                name_to_wins[row[2]] += 1
            else:
                name_to_wins.update({row[2]: 1})
    print_wimbledon_champions(name_to_wins)
    print()
    print_countries(countries)


def return_csv_file(in_file):
    """Return the contents of .csv file."""
    return csv.reader(in_file)


def print_wimbledon_champions(name_to_wins):
    """Print the champions and respective number of wins."""
    print("Wimbledon Champions:")
    for key, value in name_to_wins.items():
        print(key, value)


def print_countries(countries):
    """Print the country each champion is from in alphabetical order."""
    print(f"These {len(countries)} countries have won Wimbledon:")
    print(", ".join(sorted(countries)))


main()
