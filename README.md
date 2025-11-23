# Cluedo Game - Project 2

A text-based implementation of the classic Cluedo (Clue) board game.

## Project Structure

```
IbrahimUsmani_Project2_SourceCode/
├── app.py              # Main application and CLI interface
├── game.py             # Game logic and state management
├── board.py            # Board layout, rooms, and connections
├── player.py           # Player class definition
├── characters.py       # Character definitions and starting positions
├── weapons.py          # Weapon definitions
└── README.md           # This file
```

## Prerequisites

- Python 3.6 or higher
- No external dependencies required (uses only Python standard library)

## Installation

1. **Clone or download the repository:**
   ```bash
   # If using Git:
   git clone <repository-url>
   cd IbrahimUsmani_Project2_SourceCode
   
   # Or simply navigate to the source code directory if you have the files
   cd IbrahimUsmani_Project2_SourceCode
   ```

2. **Verify Python installation:**
   ```bash
   python3 --version
   # Should show Python 3.6 or higher
   ```

## How to Run the Game

1. **Navigate to the source code directory:**
   ```bash
   cd IbrahimUsmani_Project2_SourceCode
   ```

2. **Run the game:**
   ```bash
   python3 app.py
   ```
   
   Or on some systems:
   ```bash
   python app.py
   ```

## Game Setup

When you start the game, you will be prompted to:

1. **Enter the number of players (1-6):**
   - Default is 6 players (one for each character)
   - You can play with fewer players for testing

2. **Enter player names:**
   - Each player will be assigned a character
   - Enter a name for each player (or press Enter to use the character name)

3. **View your cards:**
   - Each player will see their cards privately
   - Press Enter to continue after viewing your cards

## How to Play

### Turn Structure

Each player's turn consists of:

1. **Roll Dice:**
   - Press Enter to roll a 6-sided die
   - The number rolled determines how many moves you can make

2. **Move Your Character:**
   - You can move to adjacent rooms or use secret passages
   - Available moves will be displayed
   - Enter the room name/number or type the room name
   - Type "PASS" to stop moving (if you have moves remaining)
   - Secret passages are free moves (don't consume movement points)

3. **Make a Suggestion (if in a room):**
   - When you enter a room, you must make a suggestion
   - Choose a Character and a Weapon
   - The suggested character and weapon will be moved to your room
   - Other players will refute if they have matching cards
   - Only the suggesting player sees which card was shown

### Rooms

The mansion contains the following rooms:
- Hall
- Lounge
- Dining Room
- Kitchen
- Ballroom
- Conservatory
- Billiard Room
- Library
- Study

### Secret Passages

- **Study ↔ Kitchen:** Secret passage between Study and Kitchen
- **Conservatory ↔ Lounge:** Secret passage between Conservatory and Lounge
- Secret passages can be used for free (no dice roll required)
- Type "SECRET_PASSAGE" or the destination room name to use a secret passage

### Characters

- Miss Scarlett
- Colonel Mustard
- Mrs. White
- Reverend Green
- Mrs. Peacock
- Professor Plum

### Weapons

- Candlestick
- Dagger
- Lead Pipe
- Revolver
- Rope
- Wrench

## Game Rules

1. **Solution:** One character, one weapon, and one room are randomly selected as the solution (hidden from all players)

2. **Cards:** Remaining cards are distributed evenly among all players

3. **Movement:**
   - Roll dice to determine movement points
   - Move between adjacent rooms
   - Entering a room ends your movement for that turn
   - Must roll dice to exit a room (cannot simply walk out)
   - Secret passages don't require dice rolls

4. **Suggestions:**
   - Must be made when entering a room
   - Suggest a Character, Weapon, and Room (room is your current room)
   - Suggested character and weapon are moved to your room
   - Other players refute if they have matching cards
   - Only you see which card refutes your suggestion

5. **Refutation:**
   - Players check their cards in turn order (starting after the suggesting player)
   - First player with a matching card shows it (only to the suggesting player)
   - If no one can refute, the suggestion stands

## Example Gameplay

```
=== Miss Scarlett's Turn ===
Current Position: Hall
Press Enter to roll dice...
Miss Scarlett rolled: 4

Moves remaining: 4
Available moves:
  1. Hallway
  2. Study
  3. Lounge

Enter your move: 2
Miss Scarlett moved to Study

Miss Scarlett is in the Study. You must make a suggestion.
Make a suggestion (Character, Weapon):

Available Characters:
  1. Miss Scarlett
  2. Colonel Mustard
  ...

Enter character name or number: 2
Enter weapon name or number: Revolver

Miss Scarlett suggests: Colonel Mustard, with the Revolver, in the Study
Colonel Mustard refutes the suggestion!
Miss Scarlett is shown: Colonel Mustard (Character card)
```

## Troubleshooting

### Common Issues

1. **"Invalid move" error:**
   - Make sure you're moving to an adjacent room
   - Check that you have moves remaining
   - Room names are case-insensitive

2. **"Invalid character/weapon" error:**
   - Use the exact character or weapon name
   - Or use the number from the list
   - Names are case-insensitive

3. **Game not starting:**
   - Make sure you're in the correct directory
   - Verify Python 3.6+ is installed
   - Check that all files are present

## Notes

- This is Part 1 of the Cluedo implementation
- The game focuses on basic gameplay mechanics
- Error handling is basic but functional
- The game continues until manually stopped
- Win conditions and accusations are not yet implemented (may be in Part 2)

## Version Control

If you used Git for version control, include the repository URL here:

```bash
git clone <your-repository-url>
```

## License

This project is part of an academic assignment.

## Author

Ibrahim Usmani

## Date

2024

