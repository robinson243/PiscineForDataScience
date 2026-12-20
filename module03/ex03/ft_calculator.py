class calculator:
    """Calculator for operations between a vector and a scalar."""

    def __init__(self, vec):
        """Store the vector to compute with."""
        self.vec = vec

    def __add__(self, object) -> None:
        """Add a scalar to each element of the vector and print it."""
        res = list(map(lambda x: x + object, self.vec))
        self.vec = res
        print(self.vec)

    def __mul__(self, object) -> None:
        """Multiply each element of the vector by a scalar and print it."""
        res = list(map(lambda x: x * object, self.vec))
        self.vec = res
        print(self.vec)

    def __sub__(self, object) -> None:
        """Subtract a scalar from each element of the vector and print it."""
        res = list(map(lambda x: x - object, self.vec))
        self.vec = res
        print(self.vec)

    def __truediv__(self, object) -> None:
        """Divide each element of the vector by a scalar and print it."""
        if object == 0:
            return (print("Division by 0 is impossible"))
        res = list(map(lambda x: x / object, self.vec))
        self.vec = res
        print(self.vec)
