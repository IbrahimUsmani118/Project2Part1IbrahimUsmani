"""
Weapons module for Cluedo game.
Defines the 6 standard Cluedo weapons.
"""

from enum import Enum


class Weapon(Enum):
    """Enumeration of all Cluedo weapons."""
    CANDLESTICK = "Candlestick"
    DAGGER = "Dagger"
    LEAD_PIPE = "Lead Pipe"
    REVOLVER = "Revolver"
    ROPE = "Rope"
    WRENCH = "Wrench"


def get_all_weapons() -> list:
    """Get a list of all weapons."""
    return list(Weapon)

