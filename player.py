"""
Player module for Cluedo game.
Defines the Player class with cards, position, and character.
"""

from typing import List, Set
from characters import Character
from board import Room
from weapons import Weapon


class Player:
    """Represents a player in the Cluedo game."""
    
    def __init__(self, name: str, character: Character, starting_position: Room):
        """
        Initialize a player.
        
        Args:
            name: Player's name
            character: The character this player is playing as
            starting_position: Starting room position
        """
        self.name = name
        self.character = character
        self.position = starting_position
        self.cards: List[object] = []  # Will contain Character, Weapon, or Room cards
        self.has_made_suggestion = False  # Track if player made suggestion this turn
    
    def add_card(self, card):
        """Add a card to the player's hand."""
        self.cards.append(card)
    
    def has_card(self, card) -> bool:
        """Check if the player has a specific card."""
        return card in self.cards
    
    def get_cards(self) -> List[object]:
        """Get all cards in the player's hand."""
        return self.cards.copy()
    
    def move_to(self, room: Room):
        """Move the player to a new room."""
        self.position = room
    
    def get_position(self) -> Room:
        """Get the player's current position."""
        return self.position
    
    def reset_turn(self):
        """Reset turn-specific flags."""
        self.has_made_suggestion = False
    
    def __str__(self) -> str:
        """String representation of the player."""
        return f"{self.name} ({self.character.value})"

