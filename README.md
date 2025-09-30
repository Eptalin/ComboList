# AKI Combo Routes
#### Video Demo:  https://youtu.be/ZQ1zyloK2d8

## Description:

My project is a terminal-based combo guide for the Street Fighter 6 character, A.K.I. Through an interactive menu in the terminal, users can select which kind of combo routes they would like to see. Once they've made their selections, the program displays the desired combo routes, along with notes about them.

### Background

I decided immediately that I wanted to make a program to serve some kind of purpose in my life, and for it to use files for data storage. I was also interested in creating something that would be intuitive for users who have no experience running programs using terminal commands, so creating an interactive menu was really attractive.

### Features
- Dynamic menu for users to obtain user input
- CSV combo database
- Combo information display

## Usage:

### Installation and Launching the Program

To install the necessary requirements, run this command in your terminal:
```
pip install requirements.txt
```
Then launch the program using:
```
python project.py
```

### How it Works

**Data:** Combos are stored in a CSV file with columns for starter type, button, route, and notes.    
**Menus:** Using the *simple-term-menu* library, the program presents a multi-level menu system.    
\- At the top level, you pick a category (starter type).    
\- At the sub level, you pick a specific button (Eg. 2MK).  
**Display:** Once you've made your selections, the program prints out rows of combo routes with their accompanying notes, which are colour coded for readability.

## Design:

### Main Files

- **combolist.csv** → A collection of combo routes for the program to use.
- **project.py** → The main program containing all functions and classes.
- **test_project.py** → The suite of tests used to ensure the program runs as expected.

### Key Functions

`main()`:  
This handles the overall flow of the program. It begins with an *ANSI escape sequence* to completely clear the terminal, then uses the *os* module to get the terminal width in order to display the menu and results correctly. This makes the program look less noisy in the terminal, and also removes the possibility of users accidentally scrolling up and away from the program.  

The bulk of this function is nested within a while-loop. This was chosen because the menu tree branches, and I needed a way to generate menus repeatedly without repeating code. Before opening the loop, I initialise a couple of variables, *'selection'* and *'category'*. Selection keeps track of what the user most recently selected in the menu, while Category keeps track of the selection in the top level menu.

Depending on the user's selection, the program will either exit gracefully, generate a menu one level deeper in tree, or print the results of the user's query to the terminal. The latter two accomplished through helper functions detailed below.

`populate_combolist()`:  
This is called at the beginning of the program to parse a CSV containing information for each combo route, and generate a list of dictionaries to be used by other helper functions. It makes use of the *csv* module.

It takes a filename, "combolist.csv" as input and open it using csv.DictReader(), then returns a list of dictionaries, with key names matching the column names of the CSV file.

`populate_menu()`:  
This function produces the menu options and title, and takes the requested page (user selection) and the combo list as arguments, it returns a list, string, and dictionary in a tuple for use in main().

First it creates a dictionary called 'mappings', where the keys are the option labels the user will see in the menu, and the values are the keys that the combo list uses to store its data, connecting what the user sees with what the program needs to see.  
The top level menu is static, so is hard coded with labels that will be easy for users to understand.  
The sub level menus change depending on the user's selection in the top menu, so are produced dynamically using data from the combo list.  

The string representing the title shown above the menu options is also created at the same time, and only differs based on whether the menu is at the top or sub level.

Lastly, the list of menu options is created from the keys of the mapping dictionary.

`display_combos()`:  
This helper function filters the combo list based on the user's selections, and returns a list for main to display.

Depending on whether the final selection was made at the top level or sub level, the program needs to use either the 'starter' or 'button' key in the combo dictionaries, and some categories, like 'drive_rush', overlap with other categories, so needed to be handled separately.   
To handle this, the function uses simple if...else statements to create the filtered list.   
Below that, a for loop is used to iterate over the combos in the filtered list, and style them for display in the terminal. 

### Menu Tree
The two-level structure of the menu the program navigates.  
Drive Impact Starters and Stun Combos do not have a sub level menu because all of their combos begin with the same buttons.
```
├── All Combo Routes
├── Light Starters
│   ├── All
│   ├── 5LP
│   ├── 2LP
│   └── 2LK
├── Medium Starters
│   ├── All
│   ├── 5MP
│   ├── 5MK
│   ├── 2MP
│   └── 2MK
├── Heavy Starters
│   ├── All
│   ├── 5HK
│   ├── 6HP
│   └── 6HK
├── Drive Rush Starters
│   ├── All
│   ├── 5MK
│   ├── 2MK
│   ├── 5MP
│   ├── 3MP
│   └── 6HK
├── Drive Impact Starters
└── Stun Combos
```

## Testing:

This project contains unit tests in a file called 'test_project.py' which can be run using the following command:
```
pytest test_pytest.py
```

There is a test to confirm that the combo list contained in the CSV is accurately loaded into a list of dictionaries, and a ficture used to inject that list into other functions for testing, along with tests of the other helper functions, ensuring the type and the contents of the returned data matches what we expect.

## Limitations/Future Improvements:

In its current form, the top level menu has hard-coded option labels. Hard coding things like that feels bad. Ideally they would be generated dynamically using the data pulled from the CSV, without needing to worry what each combo starter was called.  

A better place to code in those titles would be the CSV file itself. That way, if any new additions were made to the combo list, such as supporting combos in games that have different kinds of combo starters, the program wouldn't need any alterations in order to work.  

Another issue I had was handling Drive Rush. It's a game mechanic that changes the property of buttons that belong to other categories. So if a user selects Medium starters and the button 2MK, there will be both normal and Drive Rush combos. But if a user selects Drive Rush and 2MK, non-Drive Rush combo routes would also appear, which would be a bug. 

I had two main options to get around this:  
Option 1 - Have a condition matching both category and button. It sounds good, but it would mean that Drive Rush combos wouldn't appear when users searched for Medium starter combos using the button 2MK.  
Option 2 - Separate Drive Rush out into its own condition. Medium > 2MK will show Drive Rush combos in addition to the rest. But Drive Rush > 2MK will only show Drive Rush combos.

I ultimately chose Option 2. I felt that the user experience it provides would be better for the end user, even though it required coding specifically for one specific category from the CSV.

If I were to make this program larger and support more games, I would likely choose differently, otherwise the number of game-mechanic-specific code blocks would increase, which would become difficult to maintain over time.

This is another area where perhaps a restructuring of the CSV could help. Adding more games would add more game-specific mechanics, which could warrant having a column of their own in the CSV.
In such a case, I might change the menu system to use check boxes, and input them into the helper function using kwargs, to better handle their existence/absence.

## Acknowledgements:

I'd like to thank the makers of [Simple Term Menu](https://github.com/IngoMeyer441/simple-term-menu) for their simple library with very clear documentation, and the makers of [Figlet](http://www.figlet.org/) for the title font.

And a very special thanks to the staff and creators of [CS50’s Introduction to Programming with Python](https://cs50.harvard.edu/python/), David J. Malan, Carter Zenke, and support staff.