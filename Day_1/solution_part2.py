import math
from collections import Counter


def main() -> None:
    with open("day1_input.txt", "r") as file:
        nums = [int(line.strip()) for line in file]
        result = 1
        least_common_pairs = sorted(Counter(nums).items(), key=lambda x: x[1])
        for key, count in least_common_pairs[:3]:
            result *= key
        print(result)


def getNewLargest(d: dict) -> tuple[str, int]:
    largest = ("0", 0)
    for key, value in d.items():
        if value > largest[1]:
            largest = (key, value)
    return largest


if __name__ == "__main__":
    main()
