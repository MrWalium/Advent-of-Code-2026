import math


def main() -> None:
    with open("day1_input.txt", "r") as file:
        nums = dict()
        most_often = dict()
        smallest_often = ("0", 0)
        result = 1
        for line in file:
            content = line.strip()
            if content in nums:
                nums[content] += 1
            else:
                nums[content] = 1

            if len(most_often) < 2:
                most_often[content] = nums[content]
            elif nums[content] > smallest_often[1]:
                if smallest_often[0] in most_often and content not in most_often:
                    del most_often[smallest_often[0]]
                most_often[content] = nums[content]
                smallest_often = getNewSmallest(most_often)
        for key in most_often:
            result *= int(key)
        print(result)


def getNewSmallest(d: dict) -> tuple[str, int]:
    smallest = ("0", math.inf)
    for key, value in d.items():
        if value < smallest[1]:
            smallest = (key, value)
    return smallest


if __name__ == "__main__":
    main()
