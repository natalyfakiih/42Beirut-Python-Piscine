from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract class representing a character."""

    @abstractmethod
    def __init__(self, first_name, is_alive=True):
        """Set the first name and the health state."""
        self.first_name = first_name
        self.is_alive = is_alive

    def die(self):
        """Change is_alive from True to False."""
        self.is_alive = False


class Stark(Character):
    """Representing the Stark family."""

    def __init__(self, first_name, is_alive=True):
        """Create a Stark character."""
        super().__init__(first_name, is_alive)
