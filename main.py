def add(a: float, b: float) -> float:
    return a + b


def main() -> None:
    try:
        a = float(input("Enter a: ").strip())
        b = float(input("Enter b: ").strip())
    except ValueError:
        print("Please enter valid numbers.")
        return

    result = add(a, b)
    print(f"a + b = {result}")


if __name__ == "__main__":
    main()
