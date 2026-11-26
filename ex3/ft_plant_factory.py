class Plant:
    def __init__(
            self,
            name: str,
            height: float,
            days_old: int,
            grow_rate: float
    ) -> None:
        self.name = name.capitalize()
        self.height = height
        self.days_old = days_old
        self.grow_rate = grow_rate

    def show(self) -> None:
        stats = f"{round(self.height, 1)}cm, {self.days_old} days old"
        txt = f"{self.name}: " + stats
        print(txt)

    def grow(self) -> None:
        self.height += self.grow_rate

    def age(self) -> None:
        self.days_old += 1


def main() -> None:
    plants: list[Plant] = [
        Plant("rose", 25.0, 30, 0.8),
        Plant("oak", 200.0, 365, 1),
        Plant("cactus", 5.0, 90, 1.2),
        Plant("sunflower", 80.0, 45, 0.5),
        Plant("fern", 15.0, 120, 1.5),
    ]
    print("=== Plant Factory Output ===")
    for p in plants:
        print("Created:", end=' ')
        p.show()


if __name__ == "__main__":
    main()
