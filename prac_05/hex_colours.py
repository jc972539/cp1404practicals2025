"""
CP1404/CP5632 Practical
State names in a dictionary
File needs reformatting
"""

NAME_TO_CODE = {"aqua": "#00ffff", "blond": "#faf0be", "bole": "#7944be", "apricot": "#fbceb1",
                "amaranth": "#e52b50", "amber": "#ffbf00", "amethyst": "#9966cc",
                "beige": "#f5f5dc", "bistre": "#3d2b1f", "black": "#000000"}
print(NAME_TO_CODE)

colour = input("Enter colour: ").lower()
while colour != "":
    if colour in NAME_TO_CODE:
        print(colour, "is", NAME_TO_CODE[colour])
    else:
        print("Hex not available")
    colour = input("Enter colour: ").lower()
