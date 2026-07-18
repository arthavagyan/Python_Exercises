#!/usr/bin/env python3


class Plant:
    """A class representing a plant with growth capabilities."""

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


def ft_plant_growth() -> None:
    """Simulate a week of plant growth."""
    rose: Plant = Plant("Rose", 25.0, 30)
    initial_height: float = rose.height

    print("=== Garden Plant Growth ===")
    rose.show()

    for day in range(1, 8):
        rose.grow()
        rose.age_plant()
        print(f"=== Day {day} ===")
        rose.show()

    total_growth: float = round(rose.height - initial_height, 1)
    print(f"Growth this week: {total_growth}cm")


if __name__ == "__main__":
    ft_plant_growth()
