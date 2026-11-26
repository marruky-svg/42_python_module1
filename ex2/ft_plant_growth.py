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
    print("=== Garden Plant Growth ===")
    plant = Plant("rose", 25.0, 30, 0.8)
    initial_height = plant.height
    plant.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        plant.age()
        plant.grow()
        plant.show()
    print(f"Growth this week: {round(plant.height - initial_height, 1)}cm")


if __name__ == "__main__":
    main()
