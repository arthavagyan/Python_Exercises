#!/usr/bin/env python3


class Plant:
    """A class representing a plant with encapsulated data."""

    def __init__(self, name: str, height: float = 0.0,
                 age: int = 0) -> None:
        self._name: str = name
        self._height: float = height
        self._age: int = age

    def get_height(self) -> float:
        """Return the plant's height."""
        return self._height

    def set_height(self, height: float) -> bool:
        """Set the plant's height with validation."""
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            return False
        self._height = height
        return True

    def get_age(self) -> int:
        """Return the plant's age."""
        return self._age

    def set_age(self, age: int) -> bool:
        """Set the plant's age with validation."""
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            return False
        self._age = age
        return True

    def show(self) -> None:
        """Display plant information."""
        print(f"{self._name}: {self._height}cm, {self._age} days old")

    def grow(self, amount: float = 0.8) -> None:
        """Simulate growth by increasing height."""
        self._height = round(self._height + amount, 1)

    def age_plant(self, days: int = 1) -> None:
        """Increase the plant's age."""
        self._age += days


def ft_garden_security() -> None:
    """Demonstrate the garden security system."""
    print("=== Garden Security System ===")

    rose: Plant = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    rose.show()

    rose.set_height(25.0)
    print(f"Height updated: {int(rose.get_height())}cm")

    rose.set_age(30)
    print(f"Age updated: {rose.get_age()} days")

    if not rose.set_height(-5.0):
        print("Height update rejected")

    if not rose.set_age(-10):
        print("Age update rejected")

    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    ft_garden_security()
