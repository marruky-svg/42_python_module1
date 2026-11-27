class Plant:
    class _Stats:
        def __init__(self) -> None:
            self._grow = 0
            self._age = 0
            self._show = 0

        def count_age(self) -> None:
            self._age += 1

        def count_grow(self) -> None:
            self._grow += 1

        def count_show(self) -> None:
            self._show += 1

        def display(self) -> None:
            grow = f"{self._grow} grow, "
            age = f"{self._age} age, "
            count = f"{self._show} show"
            txt = "Stats: " + grow + age + count
            print(txt)

    def __init__(
            self,
            name: str,
            height: float,
            days_old: int,
            grow_rate: float,
    ) -> None:
        self.name = name.capitalize()
        self._height = 0.0
        self.set_height(height)
        self._days_old = 0
        self.set_age(days_old)
        self.grow_rate = grow_rate
        self._stats = self._Stats()

    def show(self) -> None:
        stats = f"{self._height:.1f}cm, {self._days_old} days old"
        txt = f"{self.name}: " + stats
        print(txt)
        self._stats.count_show()

    def grow(self, amount: float | None = None) -> None:
        if amount is None:
            amount = self.grow_rate
        self._height += amount
        self._stats.count_grow()

    def age(self, days: int | None = None) -> None:
        if days is None:
            days = 1
        self._days_old += days
        self._stats.count_age()

    def set_height(self, height: float) -> None:
        if (height < 0):
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height

    def set_age(self, days_old: int) -> None:
        if (days_old < 0):
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._days_old = days_old

    def get_age(self) -> int:
        return self._days_old

    def get_height(self) -> float:
        return self._height

    def display_stats(self) -> None:
        self._stats.display()

    @staticmethod
    def is_over_year(age: int) -> bool:
        return age > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("unknown plant", 0, 0, 0)


class Flower(Plant):
    def __init__(
            self,
            name: str,
            height: float,
            days_old: int,
            grow_rate: float,
            color: str,
    ) -> None:
        super().__init__(name, height, days_old, grow_rate)
        self.color = color
        self.bloomed = False

    def show(self) -> None:
        super().show()
        color = f" Color: {self.color}"
        print(color)
        if self.bloomed:
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")

    def bloom(self) -> None:
        self.bloomed = True


class Seed(Flower):
    def __init__(
            self,
            name: str,
            height: float,
            days_old: int,
            grow_rate: float,
            color: str,
    ) -> None:
        super().__init__(name, height, days_old, grow_rate, color)
        self.seeds = 0

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.seeds}")

    def bloom(self) -> None:
        if not self.bloomed:
            self.seeds += 42
        super().bloom()


class Tree(Plant):
    class _TreeStats(Plant._Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade = 0

        def count_shade(self) -> None:
            self._shade += 1

        def display(self) -> None:
            super().display()
            print(f" {self._shade} shade")

    def __init__(
            self,
            name: str,
            height: float,
            days_old: int,
            grow_rate: float,
            trunk_diameter: float,
    ) -> None:
        super().__init__(name, height, days_old, grow_rate)
        self.trunk_diameter = trunk_diameter
        self._stats: Tree._TreeStats = Tree._TreeStats()

    def produce_shade(self) -> None:
        shade_height = f"{self._height:.1f}cm long and"
        shade_wide = f"{self.trunk_diameter:.1f}cm wide."
        print(f"Tree {self.name} now produces a shade of", end=" ")
        print(f"{shade_height} {shade_wide}")
        self._stats.count_shade()

    def show(self) -> None:
        super().show()
        diameter = f" Trunk diameter: {self.trunk_diameter:.1f}cm"
        print(diameter)


class Vegetable(Plant):
    def __init__(
            self,
            name: str,
            height: float,
            days_old: int,
            grow_rate: float,
            harvest_season: str,
     ) -> None:
        super().__init__(name, height, days_old, grow_rate)
        self.harvest_season = harvest_season.capitalize()
        self.nutritional_value = 0

    def show(self) -> None:
        super().show()
        season = f" Harvest season: {self.harvest_season}"
        nutri_value = f" Nutritional value: {self.nutritional_value}"
        print(season)
        print(nutri_value)

    def age(self, days: int | None = None) -> None:
        if days is None:
            self.nutritional_value += 1
        else:
            self.nutritional_value += days
        super().age(days)


def display_plant(plant: Plant) -> None:
    plant.display_stats()


def main() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    f = Flower("rose", 15, 10, 0.6, "red")
    is_over_30 = f.is_over_year(30)
    is_over_400 = f.is_over_year(400)
    print(f"Is 30 days more than a year? -> {is_over_30}")
    print(f"Is 400 days more than a year? -> {is_over_400}")
    print("=== Flower")
    f.show()
    print(f"[asking the {f.name} to bloom and grow]")
    f.bloom()
    f.grow(8)
    f.show()
    print(f"[statistics for {f.name}]")
    display_plant(f)
    print("\n=== Tree")
    t = Tree("oak", 200, 365, 1.2, 5)
    t.show()
    print(f"[statistics for {t.name}]")
    display_plant(t)
    print(f"[asking the {t.name} to shade]")
    t.produce_shade()
    print(f"[statistics for {t.name}]")
    display_plant(t)
    print("\n=== Seed")
    s = Seed("sunflower", 80, 45, 1.5, "yellow")
    s.show()
    print(f"[make {s.name} grow, age and bloom]")
    s.bloom()
    s.grow(30)
    s.age(20)
    s.show()
    print(f"[statistics for {s.name}]")
    display_plant(s)
    print("\n=== Anonymous")
    a = Plant.anonymous()
    a.show()
    print(f"[statistics for {a.name}]")
    display_plant(a)


if __name__ == "__main__":
    main()
