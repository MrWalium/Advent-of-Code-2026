import math

def main() -> None:
    squares = 0
    with open("day3_input.txt", "r") as file:
        indexs = [[i for i, char in enumerate(line.rstrip()) if char == '#'] for line in file]
        for i in range(len(indexs)):
            for j in range(len(indexs[i])-1):
                for k in range(j+1, len(indexs[i])):
                    size = indexs[i][k] - indexs[i][j]
                    if i + size < len(indexs):
                        if indexs[i][j] in indexs[i + size] and indexs[i][k] in indexs[i + size]:
                            squares += 1
        print(squares)


if __name__ == "__main__":
    main()