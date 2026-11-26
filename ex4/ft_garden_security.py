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


def main() -> None:
    print("=== Garden Security System ===")
    plant = Plant("rose", 15.0, 10, 0.9)
    print("Plant created:", end=" ")
    plant.show()

    print()
    height = 25.0
    plant.set_height(height)
    print(f"Height updated: {height}cm")
    days_old = 30
    plant.set_age(days_old)
    print(f"Age updated: {days_old} days")
    print()

    plant.set_height(-40)
    plant.set_age(-5)
    print()

    print("Current state:", end=" ")
    plant.show()


if __name__ == "__main__":
    main()
