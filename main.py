import sys
from A10_TLib import mergeSort


def readValues(PFilename: str, PValues: list[int]) -> None:
    try:
        with open(PFilename, "r") as file:
            for line in file:
                line = line.strip()
                if line:
                    PValues.append(int(line))
    except FileNotFoundError:
        print("Error: File '{}' not found.".format(PFilename))
    except ValueError:
        print("Error: File contains non-integer values.")

    return None


def displayValues(PValues: list[int], PShow: bool = True) -> None:
    if PShow:
        print(", ".join(str(value) for value in PValues))


def main() -> None:

    Values: list[int] = []
    Filename = ""

    print("Program starting.")

    if len(sys.argv) == 2:
        Filename = sys.argv[1]
        print("The filename '{}' was passed via CLI.".format(Filename))
    else:
        Filename = input("Insert filename: ")

    readValues(Filename, Values)

    print("Raw '{}' -> ".format(Filename), end='')
    displayValues(Values, True)

    mergeSort(Values)

    print("Ascending '{}' -> ".format(Filename), end='')
    displayValues(Values, True)

    mergeSort(Values, False)

    print("Descending '{}' -> ".format(Filename), end='')
    displayValues(Values, True)

    return None


if __name__ == "__main__":
    main()