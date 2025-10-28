def main():
    while True:
        try:
            fraction = input("Fraction: ").strip()
            percentage = convert(fraction)
        except (ValueError, ZeroDivisionError):
            continue
        else:
            print(gauge(percentage))
            break


def convert(fraction):
    x_str, y_str = fraction.split("/")

    try:
        x = int(x_str)
        y = int(y_str)
    except ValueError:
        raise ValueError

    if y == 0:
        raise ZeroDivisionError
    if x < 0 or y < 0 or x > y:
        raise ValueError

    return round(x / y * 100)


def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
