class ProgrammingLanguage:
    """Represents programming language object."""

    def __init__(self, language, typing, reflection, year):
        """Initialise a programming language instance."""
        self.language = language
        self.typing = typing
        self.reflection = reflection
        self.year = year

    def __str__(self):
        """Return a string containing data."""
        return f"{self.language}, {self.typing} Typing, Reflection={self.reflection}, First appeared in {self.year}"

    def is_dynamic(self):
        """Returns whether type is dynamic."""
        if self.typing == "Dynamic":
            return True
        else:
            return False
