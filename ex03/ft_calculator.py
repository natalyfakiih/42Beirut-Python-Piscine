class calculator:
    """Do calculations between a vector and a scalar."""

    def __init__(self, vector):
        """Store the vector."""
        self.vector = vector

    def __add__(self, object) -> None:
        """Add the scalar to each element."""
        self.vector = [x + object for x in self.vector]
        print(self.vector)

    def __mul__(self, object) -> None:
        """Multiply each element by the scalar."""
        self.vector = [x * object for x in self.vector]
        print(self.vector)

    def __sub__(self, object) -> None:
        """Subtract the scalar from each element."""
        self.vector = [x - object for x in self.vector]
        print(self.vector)

    def __truediv__(self, object) -> None:
        """Divide each element by the scalar."""
        if object == 0:
            print("Error: division by 0")
            return
        self.vector = [x / object for x in self.vector]
        print(self.vector)
