import math


def main() -> None:
    toIndex = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    countedProgs = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
    # currInstruct = 0
    currLoc = 0
    dist = 0
    with open("day2_input.txt", "r") as file:
        instructs = file.read()
        for instruct in instructs:
            countedProgs[instruct] += 1
        newInstructs = "r" * countedProgs["r"] + \
            "v" * countedProgs["v"] + \
            "b" * countedProgs["b"] + \
            "g" * countedProgs["g"] + \
            "y" * countedProgs["y"] + \
            "o" * countedProgs["o"]
        for instruct in newInstructs:
            instructIndex = toIndex[instruct]
            dist += instructIndex - currLoc
            if instructIndex - currLoc < 1:
                dist += 6
            currLoc = instructIndex
    print(dist)


if __name__ == "__main__":
    main()
