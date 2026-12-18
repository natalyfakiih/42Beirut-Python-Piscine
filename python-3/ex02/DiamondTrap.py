from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """Representing the king, both Baratheon and Lannister."""

    def get_eyes(self):
        """Return the eyes color."""
        return self.__dict__["eyes"]

    def set_eyes(self, color):
        """Change the eyes color."""
        self.__dict__["eyes"] = color

    def get_hairs(self):
        """Return the hairs color."""
        return self.__dict__["hairs"]

    def set_hairs(self, color):
        """Change the hairs color."""
        self.__dict__["hairs"] = color

    eyes = property(get_eyes, set_eyes)
    hairs = property(get_hairs, set_hairs)
