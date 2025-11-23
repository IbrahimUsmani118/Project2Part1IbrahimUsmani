"""
Characters module for Cluedo game.
Defines the 6 standard Cluedo characters and their starting positions.
"""

from enum import Enum
from board import Room


class Character(Enum):
    """Enumeration of all Cluedo characters."""
    MISS_SCARLETT = "Miss Scarlett"
    COLONEL_MUSTARD = "Colonel Mustard"
    MRS_WHITE = "Mrs. White"
    REVEREND_GREEN = "Reverend Green"
    MRS_PEACOCK = "Mrs. Peacock"
    PROFESSOR_PLUM = "Professor Plum"


# Character starting positions
CHARACTER_STARTING_POSITIONS = {
    Character.MISS_SCARLETT: Room.HALL,
    Character.COLONEL_MUSTARD: Room.LOUNGE,
    Character.MRS_WHITE: Room.BALLROOM,
    Character.REVEREND_GREEN: Room.CONSERVATORY,
    Character.MRS_PEACOCK: Room.LIBRARY,
    Character.PROFESSOR_PLUM: Room.STUDY
}


def get_character_starting_position(character: Character) -> Room:
    """Get the starting position for a given character."""
    return CHARACTER_STARTING_POSITIONS[character]


def get_all_characters() -> list:
    """Get a list of all characters."""
    return list(Character)


