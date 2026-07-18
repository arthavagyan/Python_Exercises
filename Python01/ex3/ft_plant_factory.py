#!/usr/bin/env python3


class Plant:
    """A class representing a plant, ready to use after construction."""

    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float = 0.8) -> None:
        self.name: str = name
        self.height: float = height
        self.age: int = age
        self.growth_rate: float = growth_rate

    def show(self) -> None:
        """Display plant information."""
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def grow(self) -> None:
        """Simulate one day of growth."""
        self.height = round(self.height + self.growth_rate, 1)

    def age_plant(self) -> None:
        """Increase the plant's age by one day."""
        self.age += 1


def ft_plant_factory() -> None:
    """Create multiple plants and display them."""
    plants: list[Plant] = [
        Plant("Rose", 25.0, 30),
        Plant("Oak", 200.0, 365),
        Plant("Cactus", 5.0, 90),
        Plant("Sunflower", 80.0, 45),
        Plant("Fern", 15.0, 120),
    ]

    print("=== Plant Factory Output ===")
    for plant in plants:
        print("Created: ", end="")
        plant.show()


if __name__ == "__main__":
    ft_plant_factory()
