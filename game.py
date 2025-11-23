"""
Game module for Cluedo game.
Manages game state, solution, card distribution, and game logic.
"""

import random
from typing import List, Dict, Optional, Tuple
from board import Board, Room
from characters import Character, get_all_characters, get_character_starting_position
from weapons import Weapon, get_all_weapons
from player import Player


class Game:
    """Main game class managing Cluedo game state and logic."""
    
    def __init__(self, num_players: int = 6):
        """
        Initialize the game.
        
        Args:
            num_players: Number of players (default 6, one for each character)
        """
        self.board = Board()
        self.num_players = num_players
        self.players: List[Player] = []
        self.current_player_index = 0
        self.solution: Dict[str, object] = {}  # {character, weapon, room}
        self.deck: List[object] = []
        self.character_positions: Dict[Character, Room] = {}
        self.weapon_positions: Dict[Weapon, Room] = {}
        self.dice_roll = 0
        self.moves_remaining = 0
        
        # Initialize character and weapon positions
        self._initialize_positions()
    
    def _initialize_positions(self):
        """Initialize starting positions for all characters and weapons."""
        # Set character starting positions
        for character in get_all_characters():
            self.character_positions[character] = get_character_starting_position(character)
        
        # Distribute weapons to different rooms initially
        weapons = get_all_weapons()
        rooms = self.board.get_all_rooms()
        for i, weapon in enumerate(weapons):
            self.weapon_positions[weapon] = rooms[i % len(rooms)]
    
    def setup_game(self, player_names: List[str] = None):
        """
        Set up the game: select solution, distribute cards, create players.
        
        Args:
            player_names: Optional list of player names. If None, uses character names.
        """
        # Select solution (one character, one weapon, one room)
        all_characters = get_all_characters()
        all_weapons = get_all_weapons()
        all_rooms = self.board.get_all_rooms()
        
        solution_character = random.choice(all_characters)
        solution_weapon = random.choice(all_weapons)
        solution_room = random.choice(all_rooms)
        
        self.solution = {
            'character': solution_character,
            'weapon': solution_weapon,
            'room': solution_room
        }
        
        # Create deck (all cards except solution cards)
        self.deck = []
        for char in all_characters:
            if char != solution_character:
                self.deck.append(char)
        for weapon in all_weapons:
            if weapon != solution_weapon:
                self.deck.append(weapon)
        for room in all_rooms:
            if room != solution_room:
                self.deck.append(room)
        
        # Shuffle deck
        random.shuffle(self.deck)
        
        # Create players
        characters = get_all_characters()[:self.num_players]
        if player_names is None:
            player_names = [char.value for char in characters]
        
        for i, character in enumerate(characters):
            starting_pos = get_character_starting_position(character)
            player = Player(player_names[i], character, starting_pos)
            self.players.append(player)
            # Update character position tracking
            self.character_positions[character] = starting_pos
        
        # Distribute cards evenly among players
        self._distribute_cards()
    
    def _distribute_cards(self):
        """Distribute cards evenly among all players."""
        num_cards_per_player = len(self.deck) // len(self.players)
        remainder = len(self.deck) % len(self.players)
        
        card_index = 0
        for i, player in enumerate(self.players):
            # Some players get one extra card if remainder exists
            num_cards = num_cards_per_player + (1 if i < remainder else 0)
            for _ in range(num_cards):
                if card_index < len(self.deck):
                    player.add_card(self.deck[card_index])
                    card_index += 1
    
    def get_current_player(self) -> Player:
        """Get the current player whose turn it is."""
        return self.players[self.current_player_index]
    
    def roll_dice(self) -> int:
        """Roll a 6-sided die and return the result."""
        self.dice_roll = random.randint(1, 6)
        self.moves_remaining = self.dice_roll
        return self.dice_roll
    
    def can_move_to(self, from_room: Room, to_room: Room, use_secret_passage: bool = False) -> bool:
        """
        Check if movement from one room to another is valid.
        
        Args:
            from_room: Current room
            to_room: Destination room
            use_secret_passage: Whether this is a secret passage move
            
        Returns:
            True if movement is valid
        """
        if use_secret_passage:
            return self.board.has_secret_passage(from_room) and \
                   self.board.get_secret_passage_destination(from_room) == to_room
        
        return self.board.can_move_to(from_room, to_room)
    
    def move_player(self, player: Player, to_room: Room, use_secret_passage: bool = False) -> bool:
        """
        Move a player to a new room.
        
        Args:
            player: Player to move
            to_room: Destination room
            use_secret_passage: Whether this is a secret passage move
            
        Returns:
            True if move was successful
        """
        from_room = player.get_position()
        
        if not self.can_move_to(from_room, to_room, use_secret_passage):
            return False
        
        # Secret passages don't consume moves
        if not use_secret_passage:
            if self.moves_remaining <= 0:
                return False
            self.moves_remaining -= 1
        
        player.move_to(to_room)
        # Update character position tracking
        self.character_positions[player.character] = to_room
        
        return True
    
    def make_suggestion(self, player: Player, suggested_character: Character, 
                       suggested_weapon: Weapon, suggested_room: Room) -> Optional[object]:
        """
        Process a suggestion made by a player.
        
        Args:
            player: Player making the suggestion
            suggested_character: Suggested character
            suggested_weapon: Suggested weapon
            suggested_room: Suggested room (should be player's current room)
            
        Returns:
            Card that refutes the suggestion, or None if no one can refute
        """
        # Move suggested character to the room (if not already there)
        if self.character_positions[suggested_character] != suggested_room:
            self.character_positions[suggested_character] = suggested_room
            # Update player position if it's a player character
            for p in self.players:
                if p.character == suggested_character:
                    p.move_to(suggested_room)
        
        # Move suggested weapon to the room
        self.weapon_positions[suggested_weapon] = suggested_room
        
        # Check if any player can refute the suggestion
        # Start checking from the player after the suggesting player
        start_index = (self.current_player_index + 1) % len(self.players)
        
        for i in range(len(self.players)):
            check_index = (start_index + i) % len(self.players)
            checking_player = self.players[check_index]
            
            # Check if this player has any of the suggested cards
            if checking_player.has_card(suggested_character):
                return suggested_character
            if checking_player.has_card(suggested_weapon):
                return suggested_weapon
            if checking_player.has_card(suggested_room):
                return suggested_room
        
        # No one can refute
        return None
    
    def next_turn(self):
        """Move to the next player's turn."""
        # Reset current player's turn flags
        self.get_current_player().reset_turn()
        
        # Move to next player
        self.current_player_index = (self.current_player_index + 1) % len(self.players)
        self.moves_remaining = 0
        self.dice_roll = 0
    
    def is_in_room(self, player: Player) -> bool:
        """Check if player is in an actual room (not hallway)."""
        return self.board.is_room(player.get_position())
    
    def get_character_position(self, character: Character) -> Room:
        """Get the current position of a character."""
        return self.character_positions.get(character)
    
    def get_weapon_position(self, weapon: Weapon) -> Room:
        """Get the current position of a weapon."""
        return self.weapon_positions.get(weapon)
    
    def get_available_moves(self, player: Player) -> List[Room]:
        """Get list of rooms the player can move to from their current position."""
        current_room = player.get_position()
        available = []
        
        # Add adjacent rooms
        adjacent = self.board.get_adjacent_rooms(current_room)
        available.extend(adjacent)
        
        # Add secret passage destination if available
        if self.board.has_secret_passage(current_room):
            secret_dest = self.board.get_secret_passage_destination(current_room)
            if secret_dest:
                available.append(secret_dest)
        
        return available
    
    def get_solution(self) -> Dict[str, object]:
        """Get the game solution (for testing/debugging - normally hidden)."""
        return self.solution

