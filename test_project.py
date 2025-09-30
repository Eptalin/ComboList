import pytest
from project import populate_menu, populate_combolist, display_combos


# Fixture to load the combolist in the test modules (functions)
@pytest.fixture(scope="module")
def combolist():
    return populate_combolist("combolist.csv")


def test_populate_combolist():
    # Check the file is read correctly
    assert len(populate_combolist("combolist.csv")) == 31
    # File not found should raise
    with pytest.raises(FileNotFoundError):
        populate_combolist("combos.csv")


def test_populate_menu(combolist):
    # Generate variables to test
    options, title, mapping = populate_menu("top", combolist)

    # Check the function returns the correct data types
    assert isinstance(options, list)
    assert isinstance(title, str)
    assert isinstance(mapping, dict)

    # Check menu labels
    assert options == [
        "All Combo Routes",
        "Light Starters",
        "Medium Starters",
        "Heavy Starters",
        "Drive Rush Starters",
        "Drive Impact Starters",
        "Stun Combos",
        "",
        "Exit",
    ]

    # Check title
    assert title == "What combos would you like to see?\n"

    # Check mapping works
    assert mapping["Medium Starters"] == "medium"
    assert mapping["Exit"] == "exit"


    options, title, mapping = populate_menu("medium", combolist)

    # Check title
    assert title == "What button starter would you like to use?\n"

    # Check menu labels
    assert options == [
        "All",
        "5MK",
        "2MP",
        "5MP",
        "2MK",
        "",
        "Exit",
    ]

    # Check mapping works
    assert mapping["2MK"] == "2MK"
    assert mapping["Exit"] == "exit"


def test_display_combos(combolist):
    assert display_combos(combolist, "5LP", "light") == ['\x1b[91mRoute: \x1b[0m5LP~LP > 236HP\n \x1b[94mNote: \x1b[96m5f starter. Target combo into a knockdown.\x1b[0m']