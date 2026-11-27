class Plant:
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

    def show(self) -> None:
        stats = f"{self._height:.1f}cm, {self._days_old} days old"
        txt = f"{self.name}: " + stats
        print(txt)

    def grow(self) -> None:
        self._height += self.grow_rate

    def age(self) -> None:
        self._days_old += 1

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


class Tree(Plant):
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

    def produce_shade(self) -> None:
        shade_height = f"{self._height:.1f}cm long and"
        shade_wide = f"{self.trunk_diameter:.1f}cm wide."
        print(f"Tree {self.name} now produces a shade of", end=" ")
        print(f"{shade_height} {shade_wide}")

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

    def age(self) -> None:
        self.nutritional_value += 1
        super().age()


def main() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    f = Flower("rose", 10, 4, 0.6, "red")
    f.show()
    print(f"[asking the {f.name} to bloom]")
    f.bloom()
    f.show()
    print("\n=== Tree")
    t = Tree("oak", 200, 365, 1.2, 5)
    t.show()
    print(f"[asking the {t.name} to shade]")
    t.produce_shade()
    print("\n=== Vegetable")
    v = Vegetable("tomato", 5, 10, 2.1, "april")
    v.show()
    print(f"[make {v.name} grow and age for 20 days]")
    for _ in range(0, 20):
        v.age()
        v.grow()
    v.show()


if __name__ == "__main__":
    main()
