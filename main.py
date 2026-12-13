
byte_min = 0
byte_max = 255


def collect_bytes(PPrompt: str) -> int:
    try:
        value = int(PPrompt)
    except ValueError:
        raise ValueError

    if value < byte_min or value > byte_max:
        raise ValueError

    return value


def show_bytes(PRed: int, PGreen: int, PBlue: int) -> None:
    print("RGB Details:")
    print("- Red {}".format(PRed))
    print("- Green {}".format(PGreen))
    print("- Blue {}".format(PBlue))
    print("- Binary {:08b} {:08b} {:08b}".format(PRed, PGreen, PBlue))
    print("- Hex #{:02x}{:02x}{:02x}".format(PRed, PGreen, PBlue))


def main() -> None:
    print("Program starting.")

    try:
        red = collect_bytes(input("Insert red: "))
        green = collect_bytes(input("Insert green: "))
        blue = collect_bytes(input("Insert blue: "))
        show_bytes(red, green, blue)

    except ValueError:
        print("Couldn't perform the designed task due to the invalid input values.")

    print("Program ending.")


if __name__ == "__main__":
    main()

