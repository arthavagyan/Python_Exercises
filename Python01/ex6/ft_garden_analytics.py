#!/usr/bin/env python3


class Plant:
    """Base class representing a plant with analytics."""

    class Stats:
        """Nested class to track method call statistics."""

        def __init__(self) -> None:
            self._grow_count: int = 0
            self._age_count: int = 0
            self._show_count: int = 0

        def record_grow(self) -> None:
            """Record a grow() call."""
            self._grow_count += 1

        def record_age(self) -> None:
            """Record an age() call."""
            self._age_count += 1

        def record_show(self) -> None:
            """Record a show() call."""
            self._show_count += 1

        def display(self) -> None:
            """Display statistics."""
            print(f"Stats: {self._grow_count} grow, "
                  f"{self._age_count} age, "
                  f"{self._show_count} show")

    def __init__(self, name: str, height: float = 0.0,
                 age: int = 0) -> None:
        self._name: str = name
        self._height: float = height
        self._age: int = age
        self._stats: Plant.Stats = Plant.Stats()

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
        self._stats.record_show()
        print(f"{self._name}: {self._height}cm, {self._age} days old")

    def grow(self, amount: float = 0.8) -> None:
        """Simulate growth by increasing height."""
        self._stats.record_grow()
        self._height = round(self._height + amount, 1)

    def age_plant(self, days: int = 1) -> None:
        """Increase the plant's age."""
        self._stats.record_age()
        self._age += days

    def get_stats(self) -> 'Plant.Stats':
        """Return the plant's statistics object."""
        return self._stats

    @staticmethod
    def is_older_than_year(age: int) -> bool:
        """Check if the given age is older than one year (365 days)."""
        return age > 365

    @classmethod
    def create_anonymous(cls) -> 'Plant':
        """Create an anonymous plant with default values."""
        return cls("Unknown plant", 0.0, 0)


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
        """Display flower information."""
        super().show()
        print(f"Color: {self.color}")
        if self._has_bloomed:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Tree(Plant):
    """A plant subclass representing a tree."""

    class Stats(Plant.Stats):
        """Extended stats for trees with shade tracking."""

        def __init__(self) -> None:
            super().__init__()
            self._shade_count: int = 0

        def record_shade(self) -> None:
            """Record a produce_shade() call."""
            self._shade_count += 1

        def display(self) -> None:
            """Display tree statistics including shade count."""
            super().display()
            print(f"{self._shade_count} shade")

    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter: float = trunk_diameter
        self._stats: Tree.Stats = Tree.Stats()

    def produce_shade(self) -> None:
        """Display shade information based on tree dimensions."""
        self._stats.record_shade()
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


class Seed(Flower):
    """A flower subclass that produces seeds after blooming."""

    def __init__(self, name: str, height: float, age: int,
                 color: str, seeds: int = 0) -> None:
        super().__init__(name, height, age, color)
        self.seeds: int = seeds

    def bloom(self, seed_count: int = 42) -> None:
        """Make the seed flower bloom and produce seeds."""
        super().bloom()
        self.seeds = seed_count

    def show(self) -> None:
        """Display seed information."""
        super().show()
        print(f"Seeds: {self.seeds}")


def display_statistics(plant: Plant) -> None:
    """Display statistics for any kind of plant."""
    plant.get_stats().display()


def ft_garden_analytics() -> None:
    """Demonstrate garden analytics features."""
    print("=== Garden statistics ===")

    # Static method: check year-old
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> "
          f"{Plant.is_older_than_year(30)}")
    print(f"Is 400 days more than a year? -> "
          f"{Plant.is_older_than_year(400)}")

    # Flower with statistics
    print("=== Flower")
    rose: Flower = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[statistics for Rose]")
    display_statistics(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow(8.0)
    rose.bloom()
    rose.show()
    print("[statistics for Rose]")
    display_statistics(rose)

    # Tree with statistics
    print("=== Tree")
    oak: Tree = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[statistics for Oak]")
    display_statistics(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    display_statistics(oak)

    # Seed
    print("=== Seed")
    sunflower: Seed = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30.0)
    sunflower.age_plant(20)
    sunflower.bloom(42)
    sunflower.show()
    print("[statistics for Sunflower]")
    display_statistics(sunflower)

    # Anonymous plant
    print("=== Anonymous")
    anon: Plant = Plant.create_anonymous()
    anon.show()
    print("[statistics for Unknown plant]")
    display_statistics(anon)


if __name__ == "__main__":
    ft_garden_analytics()
