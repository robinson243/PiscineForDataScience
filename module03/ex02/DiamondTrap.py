from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """Represent King Joffrey, heir of the Baratheon and Lannister families."""

    def set_eyes(self, color):
        """Set the eye color of the king."""
        self.eyes = color

    def set_hairs(self, color):
        """Set the hair color of the king."""
        self.hairs = color

    def get_eyes(self):
        """Return the eye color of the king."""
        return self.eyes

    def get_hairs(self):
        """Return the hair color of the king."""
        return self.hairs

    eye_color = property(get_eyes, set_eyes)
    hair_color = property(get_hairs, set_hairs)
