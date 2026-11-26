def show_plant(name: str, height: int, age: int) -> None:
    print("=== Welcome to My Garden ===")
    text = f"""Plant: {name.capitalize()}
Height: {height}cm
Age: {age} days\n"""
    print(text)
    print("=== End of Program ===")


if __name__ == "__main__":
    name = "rose"
    height = 25
    age = 30
    show_plant(name, height, age)
