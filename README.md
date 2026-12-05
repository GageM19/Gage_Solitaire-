# Gage_Solitaire-
A desktop game based on the classic card game Solitaire. Coded in Python and using the pygame library to create an interactive GUI and user experience.

# Third party libraries used
This program will take advantege of the resources found in the pygames library. this allows me to create the graphical interface for the game and provides user input functions. It will also use the pytest library for the core functions tests.

# Features
* Standard solitaire rules (random shuffle, one card draw, unlimited card recycling)
* Mouse drag and drop mechanics for easy user interaction
* Auto card to foundation with eligible cards using right click
* Move counter 
* Repeatable games using seed (changable in main.py)

# Controls
* Draw card/ recycle waste - left click stock area
* Move card or stack of cards - hold left mouse button, drag to destination, and release
* send eligible card to foundation - right click card
* Start new game - press N

# Required Installs
* pytest (python -m pip install pytest)
* pygame (python -m pip install pygame)

# Program and test running
* run solitest (python -m pytest solitaire/solitest.py -v )
* run main (python -m solitaire.main)

# Object Oriented Programming 
The program will be focused on specific classes that preform specific tasks within the games code.
examples of these classes are:

    Card class - creates the building blocks for the individual cards like rank and suit, as well as whether or not the card is face up.

    Deck class - Handles the deck structure as well as including functions for drawing cards, shuffling cards, and dealing the cards to the appropriate piles.

    Pile class - Responsible for creating the 4 distinct piles neede for solitaire (stock, waste, tableau, and foundation)

    Display class - Builds the visual game board such as the size of the window, the spacing of the differnt piles, and the graphics of the cards.

    InputHandler class - uses pygame to manage input events such as clicking, dragging, and dropping the cards or other game buttons. 

    GameEngine class - compiles all the pieces of th game and builds the actual game state. 

![Solitaire Diagram](Solitaire_diagram.png)

