"""
Board module for Cluedo game.
Defines the mansion layout, rooms, connections, and secret passages.
"""

from enum import Enum
from typing import Dict, List, Set, Tuple, Optional


class Room(Enum):
    """Enumeration of all rooms in the mansion."""
    HALL = "Hall"
    LOUNGE = "Lounge"
    DINING_ROOM = "Dining Room"
    KITCHEN = "Kitchen"
    BALLROOM = "Ballroom"
    CONSERVATORY = "Conservatory"
    BILLIARD_ROOM = "Billiard Room"
    LIBRARY = "Library"
    STUDY = "Study"


class Board:
    """
    Represents the Cluedo mansion board.
    Uses a graph structure where rooms are nodes and connections are edges.
    """
    
    def __init__(self):
        """Initialize the board with room connections and secret passages."""
        # Define room connections (adjacent rooms that can be moved between)
        # Layout: 3x3 grid
        # Top: Study - Hall - Lounge
        # Middle: Library - Billiard Room - Dining Room
        # Bottom: Conservatory - Ballroom - Kitchen
        self.connections: Dict[Room, Set[Room]] = {
            # Top row
            Room.STUDY: {Room.HALL, Room.LIBRARY},
            Room.HALL: {Room.STUDY, Room.LOUNGE, Room.BILLIARD_ROOM},
            Room.LOUNGE: {Room.HALL, Room.DINING_ROOM},
            # Middle row
            Room.LIBRARY: {Room.STUDY, Room.BILLIARD_ROOM, Room.CONSERVATORY},
            Room.BILLIARD_ROOM: {Room.HALL, Room.LIBRARY, Room.DINING_ROOM, Room.BALLROOM},
            Room.DINING_ROOM: {Room.LOUNGE, Room.BILLIARD_ROOM, Room.KITCHEN},
            # Bottom row
            Room.CONSERVATORY: {Room.LIBRARY, Room.BALLROOM},
            Room.BALLROOM: {Room.BILLIARD_ROOM, Room.CONSERVATORY, Room.KITCHEN},
            Room.KITCHEN: {Room.DINING_ROOM, Room.BALLROOM}
        }
        
        # Define secret passages (bidirectional)
        self.secret_passages: Dict[Room, Room] = {
            Room.STUDY: Room.KITCHEN,
            Room.KITCHEN: Room.STUDY,
            Room.CONSERVATORY: Room.LOUNGE,
            Room.LOUNGE: Room.CONSERVATORY
        }
        
        # Room positions for display (abstract grid representation)
        # Format: (row, col) for visualization purposes
        self.room_positions: Dict[Room, Tuple[int, int]] = {
            Room.STUDY: (0, 0),
            Room.HALL: (0, 1),
            Room.LOUNGE: (0, 2),
            Room.LIBRARY: (1, 0),
            Room.BILLIARD_ROOM: (1, 1),
            Room.DINING_ROOM: (1, 2),
            Room.CONSERVATORY: (2, 0),
            Room.BALLROOM: (2, 1),
            Room.KITCHEN: (2, 2)
        }
    
    def get_adjacent_rooms(self, room: Room) -> Set[Room]:
        """Get all rooms adjacent to the given room (excluding secret passages)."""
        return self.connections.get(room, set())
    
    def has_secret_passage(self, room: Room) -> bool:
        """Check if a room has a secret passage."""
        return room in self.secret_passages
    
    def get_secret_passage_destination(self, room: Room) -> Optional[Room]:
        """Get the destination room via secret passage from the given room."""
        return self.secret_passages.get(room)
    
    def can_move_to(self, from_room: Room, to_room: Room) -> bool:
        """Check if movement is possible from one room to another."""
        # Check normal connections
        if to_room in self.get_adjacent_rooms(from_room):
            return True
        # Check secret passages
        if self.has_secret_passage(from_room):
            if self.get_secret_passage_destination(from_room) == to_room:
                return True
        return False
    
    def is_room(self, room: Room) -> bool:
        """Check if the given room is an actual room."""
        return room in self.connections
    
    def get_all_rooms(self) -> List[Room]:
        """Get a list of all actual rooms."""
        return list(self.connections.keys())


