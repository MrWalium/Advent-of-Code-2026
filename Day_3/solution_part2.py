import math

def main() -> None:
    squares = 0
    with open("day3_input.txt", "r") as file:
        indexs = [[i for i, char in enumerate(line.rstrip()) if char == '#'] for line in file]

        # for i in range(len(indexs)):
        #     for j in range(len(indexs[i])-1):
        #         for k in range(j+1, len(indexs[i])):
        #             size = indexs[i][k] - indexs[i][j]
        #             if i + size < len(indexs):
        #                 if indexs[i][j] in indexs[i + size] and indexs[i][k] in indexs[i + size]:
        #                     squares += 1
        for i1 in range(len(indexs)):
            for j1 in range(len(indexs[i1])):
                for i2 in range(i1, len(indexs)):
                    for j2 in range(len(indexs[i2])):
                        if i1 == i2 and j2 <= j1: continue
                        horizDist = indexs[i2][j2] - indexs[i1][j1]
                        vertDist = i2-i1
                        if horizDist < 0: continue
                        if horizDist == 0 and vertDist >= 0: continue
                        point3Row = horizDist + i1
                        if point3Row >= len(indexs):
                            continue
                        point3Column = indexs[i1][j1] - vertDist
                        if point3Column not in indexs[point3Row]:
                            continue
                        point4Row = point3Row + vertDist
                        if point4Row >= len(indexs):
                            continue
                        point4Column = point3Column + horizDist
                        if point4Column not in indexs[point4Row]:
                            continue

                        squares += 1
        print(squares)


if __name__ == "__main__":
    main()