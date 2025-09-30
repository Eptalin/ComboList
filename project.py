import csv
import os
import sys

from simple_term_menu import TerminalMenu


class Colors:
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    GREY = "\033[1;30m"
    PURPLE = "\033[95m"
    RESET = "\033[0m"


def main():

    # Completely clear the terminal (including scrollback)
    os.system("echo -e \\\\033c")
    # Create full-width horizontal lines for use in the terminal
    width = os.get_terminal_size().columns
    horizontal_line = "—" * width

    # Display title card
    print(f"{Colors.PURPLE}    _      _  __  ___      ____                _             _     _     _   \n   / \    | |/ / |_ _|    / ___|___  _ __ ___ | |__   ___   | |   (_)___| |_ \n  / _ \   | ' /   | |    | |   / _ \| '_ ` _ \| '_ \ / _ \  | |   | / __| __|\n / ___ \ _| . \ _ | | _  | |__| (_) | | | | | | |_) | (_) | | |___| \__ \ |_ \n/_/   \_(_)_|\_(_)___(_)  \____\___/|_| |_| |_|_.__/ \___/  |_____|_|___/\__|")
    print(f"\n{horizontal_line}\n{Colors.RESET}")
    
    # Populate Combo List
    combolist = populate_combolist("combolist.csv")
    # Keep track of user menu selections
    selection = "top"
    category = ""

    while True:
        # Present menu to user in terminal
        options, title, mapping = populate_menu(selection, combolist)
        terminal_menu = TerminalMenu(options, title=title, skip_empty_entries=True)
        index = terminal_menu.show()
        # Store user's selection
        selection = mapping[options[index]]

        if selection == "exit":
            sys.exit()

        elif category == "" and selection in ("light", "medium", "heavy", "drive_rush"):
            # End current loop and create sub menu
            category = selection
            continue

        else:
            # Print requested combo routes
            print("Combo List:")
            for combo in display_combos(combolist, selection, category):
                print(f"{Colors.GREY}{horizontal_line}{Colors.RESET}")
                print(combo, "\n")
            print(f"{Colors.PURPLE}{horizontal_line}{Colors.RESET}")
            break


def display_combos(combolist, selection, category):

    combos = []
    # If a user selects All in the top menu
    if selection == "all":
        filtered = combolist

    # If a user selected All in a sub menu
    elif selection == category:
        filtered = [c for c in combolist if c["starter"] == category]

    # Drive rush overlaps with other categories, so handle separate
    elif category == "drive_rush":
        filtered = [
            c for c in combolist
            if c["starter"] == category and c["button"] == selection
        ]

    # If we came here through the sub menu
    elif category:
        filtered = [c for c in combolist if c["button"] == selection]

    # If we came here through the top menu
    else:
        filtered = [c for c in combolist if c["starter"] == selection]

    for combo in filtered:
        route = f"{Colors.RED}Route: {Colors.RESET}{combo["route"]}"
        note = f"{Colors.BLUE}Note: {Colors.CYAN}{combo["note"]}"
        combos.append(f"{route}\n {note}{Colors.RESET}")
    return combos


def populate_menu(page, combolist):

    # Top level of the menu
    if page == "top":
        mapping = {
            "All Combo Routes": "all",
            "Light Starters": "light",
            "Medium Starters": "medium",
            "Heavy Starters": "heavy",
            "Drive Rush Starters": "drive_rush",
            "Drive Impact Starters": "drive_impact",
            "Stun Combos": "stun",
            "": "",
            "Exit": "exit",
        }
        title = "What combos would you like to see?\n"

    # Sub menu
    if page in ("light", "medium", "heavy", "drive_rush"):
        # Generate the button dicts dynamically
        mapping = {"All": f"{page}"}
        for c in combolist:
            if c["starter"] == page:
                mapping[c["button"]] = c["button"]
        mapping[""] = ""
        mapping["Exit"] = "exit"
        title = "What button starter would you like to use?\n"

    options = list(mapping.keys())
    return (options, title, mapping)


def populate_combolist(filename):

    with open(filename) as f:
        reader = csv.DictReader(f)
        return [
            {
                "starter": row["starter"],
                "button": row["button"],
                "route": row["route"],
                "note": row["note"],
            }
            for row in reader
        ]


if __name__ == "__main__":
    main()
