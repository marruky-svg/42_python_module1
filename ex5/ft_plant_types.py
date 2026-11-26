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

    def show(self):
        stats = f"{self._height:.1f}cm, {self._days_old} days old"
        color = f" Color: {self.color}"
        txt = f"{self.name}: " + stats
        print(txt)
        print(color)
        if self.bloomed:
            print(f" {self.name} is blooming beatifully!")
        else:
            print(f" {self.name} has not bloomed yet")

    def bloom(self) -> None:
        self.bloomed = True


class Tree(Plant):
    def __init__(
            self,
            name,
            height,
            days_old,
            grow_rate
    ) -> None:
        super().__init__(name, height, days_old, grow_rate)


class Vegetable(Plant):
    pass


def main() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    f = Flower("rose", 10, 4, 0.6, "red")
    f.show()
    print(f"[asking the {f.name} to bloom]")
    f.bloom()
    f.show()


if __name__ == "__main__":
    main()
