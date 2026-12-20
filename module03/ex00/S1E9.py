from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract base class representing a Game of Thrones character."""

    @abstractmethod
    def __init__(self, first_name, is_alive=True):
        """Initialize the character with a first name and a life state."""
        self.first_name = first_name
        self.is_alive = is_alive

    def die(self):
        """Kill the character by setting is_alive to False."""
        self.is_alive = False


class Stark(Character):
    """Represent a member of the Stark family."""

    def __init__(self, first_name, is_alive=True):
        """Create a Stark character."""
        super().__init__(first_name, is_alive)
