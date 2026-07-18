#!/usr/bin/env python3


class Plant:
    """Base class representing a plant with encapsulated data."""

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


class Flower(Plant):
    """A plant subclass representing a flower."""

    def __init__(self, name: str, height: float, age: int,
                 color: str) -> None:
        super().__init__(name, height, age)
        self.color: str = color
        self._has_bloomed: bool = False

    def bloom(self) -> None:
        """Make the flower bloom."""
        self._has_bloomed = True

    def show(self) -> None:
        """Display flower information including color and bloom status."""
        super().show()
        print(f"Color: {self.color}")
        if self._has_bloomed:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Tree(Plant):
    """A plant subclass representing a tree."""

    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter: float = trunk_diameter

    def produce_shade(self) -> None:
        """Display shade information based on tree dimensions."""
        print(f"Tree {self._name} now produces a shade of "
              f"{self._height}cm long and "
              f"{self.trunk_diameter}cm wide.")

    def show(self) -> None:
        """Display tree information including trunk diameter."""
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    """A plant subclass representing a vegetable."""

    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str,
                 nutritional_value: int = 0) -> None:
        super().__init__(name, height, age)
        self.harvest_season: str = harvest_season
        self.nutritional_value: int = nutritional_value

    def grow(self, amount: float = 2.1) -> None:
        """Grow the vegetable."""
        super().grow(amount)

    def age_plant(self, days: int = 1) -> None:
        """Age the vegetable and increase nutritional value."""
        super().age_plant(days)
        self.nutritional_value += 1

    def show(self) -> None:
        """Display vegetable information."""
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")


def ft_plant_types() -> None:
    """Demonstrate specialized plant types."""
    print("=== Garden Plant Types ===")

    # Flower
    print("=== Flower")
    rose: Flower = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    # Tree
    print("=== Tree")
    oak: Tree = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    # Vegetable
    print("=== Vegetable")
    tomato: Vegetable = Vegetable("Tomato", 5.0, 10, "April", 0)
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.grow()
        tomato.age_plant()
    tomato.show()


if __name__ == "__main__":
    ft_plant_types()
