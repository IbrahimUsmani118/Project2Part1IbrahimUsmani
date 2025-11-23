"""
Main application for Cluedo game.
Command-line interface for playing the game.
"""

import sys
from game import Game
from board import Room
from characters import Character, get_all_characters
from weapons import Weapon, get_all_weapons


class CluedoCLI:
    """Command-line interface for the Cluedo game."""
    
    def __init__(self):
        """Initialize the CLI."""
        self.game = None
        self.running = True
    
    def print_separator(self):
        """Print a visual separator."""
        print("\n" + "="*70 + "\n")
    
    def print_board_state(self):
        """Print the current state of the board."""
        print("\n--- Current Board State ---")
        print("Character Positions:")
        for char, room in self.game.character_positions.items():
            player_name = "N/A"
            for p in self.game.players:
                if p.character == char:
                    player_name = p.name
                    break
            print(f"  {char.value}: {room.value} (Player: {player_name})")
        
        print("\nWeapon Positions:")
        for weapon, room in self.game.weapon_positions.items():
            print(f"  {weapon.value}: {room.value}")
        print()
    
    def print_player_cards(self, player):
        """Print a player's cards."""
        print(f"\n{player.name}'s Cards:")
        if not player.cards:
            print("  No cards")
        else:
            for card in player.cards:
                if isinstance(card, Character):
                    print(f"  Character: {card.value}")
                elif isinstance(card, Weapon):
                    print(f"  Weapon: {card.value}")
                elif isinstance(card, Room):
                    print(f"  Room: {card.value}")
        print()
    
    def get_player_input(self, prompt: str) -> str:
        """Get input from the player."""
        try:
            return input(prompt).strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nGame interrupted. Goodbye!")
            sys.exit(0)
    
    def wait_for_enter(self, message: str = "Press Enter to continue..."):
        """Wait for the player to press Enter."""
        self.get_player_input(message)
    
    def parse_move_command(self, command: str, current_room: Room) -> tuple:
        """
        Parse a move command.
        
        Returns:
            (destination_room, use_secret_passage) or (None, None) if invalid
        """
        command = command.upper().strip()
        
        # Check for secret passage commands
        if "SECRET" in command or "PASSAGE" in command:
            if self.game.board.has_secret_passage(current_room):
                dest = self.game.board.get_secret_passage_destination(current_room)
                if dest:
                    return (dest, True)
            print("No secret passage available from this room.")
            return (None, None)
        
        # Try to parse room name
        for room in Room:
            if room.value.upper() in command or room.name.upper() in command:
                return (room, False)
        
        return (None, None)
    
    def get_suggestion_from_player(self, player, room: Room) -> tuple:
        """
        Get a suggestion from the player.
        
        Returns:
            (character, weapon) or (None, None) if invalid
        """
        print(f"\n{player.name}, you are in the {room.value}.")
        print("Make a suggestion (Character, Weapon):")
        
        # Show available characters
        print("\nAvailable Characters:")
        for i, char in enumerate(get_all_characters(), 1):
            print(f"  {i}. {char.value}")
        
        # Get character choice
        char_input = self.get_player_input("\nEnter character name or number: ").strip()
        suggested_character = None
        
        # Try to parse as number
        try:
            char_num = int(char_input)
            if 1 <= char_num <= len(get_all_characters()):
                suggested_character = get_all_characters()[char_num - 1]
        except ValueError:
            # Try to parse as name
            for char in get_all_characters():
                if char.value.upper() == char_input.upper():
                    suggested_character = char
                    break
        
        if not suggested_character:
            print("Invalid character. Please try again.")
            return (None, None)
        
        # Show available weapons
        print("\nAvailable Weapons:")
        for i, weapon in enumerate(get_all_weapons(), 1):
            print(f"  {i}. {weapon.value}")
        
        # Get weapon choice
        weapon_input = self.get_player_input("\nEnter weapon name or number: ").strip()
        suggested_weapon = None
        
        # Try to parse as number
        try:
            weapon_num = int(weapon_input)
            if 1 <= weapon_num <= len(get_all_weapons()):
                suggested_weapon = get_all_weapons()[weapon_num - 1]
        except ValueError:
            # Try to parse as name
            for weapon in get_all_weapons():
                if weapon.value.upper() == weapon_input.upper():
                    suggested_weapon = weapon
                    break
        
        if not suggested_weapon:
            print("Invalid weapon. Please try again.")
            return (None, None)
        
        return (suggested_character, suggested_weapon)
    
    def handle_player_turn(self, player):
        """Handle a single player's turn."""
        self.print_separator()
        print(f"=== {player.name}'s Turn ({player.character.value}) ===")
        print(f"Current Position: {player.position.value}")
        
        # Show player's cards
        self.print_player_cards(player)
        
        # Roll dice
        self.wait_for_enter(f"{player.name}, press Enter to roll dice...")
        dice_result = self.game.roll_dice()
        print(f"\n{player.name} rolled: {dice_result}")
        self.game.moves_remaining = dice_result
        
        # Movement phase
        moved_to_room = False
        while self.game.moves_remaining > 0:
            print(f"\nMoves remaining: {self.game.moves_remaining}")
            print(f"Current position: {player.position.value}")
            
            # Get available moves
            available_rooms = self.game.get_available_moves(player)
            print("\nAvailable moves:")
            for i, room in enumerate(available_rooms, 1):
                move_type = ""
                if self.game.board.has_secret_passage(player.position) and \
                   self.game.board.get_secret_passage_destination(player.position) == room:
                    move_type = " (SECRET PASSAGE - free move)"
                print(f"  {i}. {room.value}{move_type}")
            print("  Or type: SECRET_PASSAGE (if available)")
            
            move_command = self.get_player_input("\nEnter your move (room name/number, or 'PASS' to stop): ").strip()
            
            if move_command.upper() == "PASS" or move_command == "":
                break
            
            # Parse move
            dest_room, use_secret = self.parse_move_command(move_command, player.position)
            
            if dest_room is None:
                # Try parsing as number
                try:
                    move_num = int(move_command)
                    if 1 <= move_num <= len(available_rooms):
                        dest_room = available_rooms[move_num - 1]
                        # Check if it's a secret passage
                        if self.game.board.has_secret_passage(player.position) and \
                           self.game.board.get_secret_passage_destination(player.position) == dest_room:
                            use_secret = True
                except ValueError:
                    print("Invalid move. Please try again.")
                    continue
            
            if dest_room and self.game.move_player(player, dest_room, use_secret):
                print(f"\n{player.name} moved to {dest_room.value}")
                
                # If moved to a room (not hallway), must make suggestion (entering a room)
                if self.game.board.is_room(dest_room):
                    current_room = player.position
                    print(f"\n{player.name} entered the {current_room.value}. You must make a suggestion.")
                    
                    suggested_char, suggested_weapon = self.get_suggestion_from_player(player, current_room)
                    
                    if suggested_char and suggested_weapon:
                        print(f"\n{player.name} suggests: {suggested_char.value}, with the {suggested_weapon.value}, in the {current_room.value}")
                        
                        # Process suggestion
                        refuting_card = self.game.make_suggestion(player, suggested_char, suggested_weapon, current_room)
                        
                        if refuting_card:
                            # Find who refuted
                            refuting_player = None
                            for p in self.game.players:
                                if p.has_card(refuting_card):
                                    refuting_player = p
                                    break
                            
                            if refuting_player and refuting_player != player:
                                print(f"\n{refuting_player.name} refutes the suggestion!")
                                # Show the refuting card only to the suggesting player
                                if isinstance(refuting_card, Character):
                                    print(f"{player.name} is shown: {refuting_card.value} (Character card)")
                                elif isinstance(refuting_card, Weapon):
                                    print(f"{player.name} is shown: {refuting_card.value} (Weapon card)")
                                elif isinstance(refuting_card, Room):
                                    print(f"{player.name} is shown: {refuting_card.value} (Room card)")
                            else:
                                print(f"\n{player.name} refutes their own suggestion (they have a matching card).")
                        else:
                            print("\nNo one can refute the suggestion!")
                    
                    # Movement ends when entering a room
                    break
            else:
                print("Invalid move. Please try again.")
        
        # Update board state
        self.print_board_state()
        
        # End turn
        self.wait_for_enter(f"\n{player.name}'s turn is over. Press Enter to continue...")
        self.game.next_turn()
    
    def setup_game(self):
        """Set up a new game."""
        print("Welcome to Cluedo!")
        print("\nHow many players? (1-6, default: 6)")
        num_players_input = self.get_player_input("Enter number of players: ").strip()
        
        try:
            num_players = int(num_players_input) if num_players_input else 6
            if num_players < 1 or num_players > 6:
                print("Invalid number of players. Using default: 6")
                num_players = 6
        except ValueError:
            print("Invalid input. Using default: 6")
            num_players = 6
        
        # Get player names
        player_names = []
        characters = get_all_characters()[:num_players]
        print(f"\nSetting up game for {num_players} players:")
        for char in characters:
            name = self.get_player_input(f"Enter name for {char.value}: ").strip()
            if not name:
                name = char.value
            player_names.append(name)
        
        # Initialize and setup game
        self.game = Game(num_players)
        self.game.setup_game(player_names)
        
        print("\n" + "="*70)
        print("Game Setup Complete!")
        print("="*70)
        print("\nThe solution has been selected and cards have been distributed.")
        print("Each player can see their own cards.")
        self.print_board_state()
        
        # Show each player their cards (privately)
        for player in self.game.players:
            self.print_separator()
            print(f"{player.name}, here are your cards:")
            self.print_player_cards(player)
            self.wait_for_enter(f"{player.name}, press Enter when you've seen your cards...")
    
    def run(self):
        """Run the main game loop."""
        self.setup_game()
        
        print("\n" + "="*70)
        print("Game Starting!")
        print("="*70)
        
        turn_count = 0
        max_turns = 100  # Prevent infinite loops
        
        while self.running and turn_count < max_turns:
            player = self.game.get_current_player()
            self.handle_player_turn(player)
            turn_count += 1
            
            # Check for game end conditions (can be expanded)
            # For now, just continue playing
        
        print("\nGame ended.")


def main():
    """Main entry point."""
    try:
        cli = CluedoCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\n\nGame interrupted. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

