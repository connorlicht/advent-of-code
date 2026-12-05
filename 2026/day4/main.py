def part1():
    with open("input.txt", "r") as file:
        array = [list(line.rstrip()) for line in file.readlines()]

    result = 0
    for line in array:
        min_length = has_shorter_pattern(line)
        result += min_length

    print(result)

def part2():
    with open("input.txt", "r") as file:
        line = [char for line in file for char in line.rstrip()]

    result = 0
    min_length = has_shorter_pattern(line)
    result += min_length

    print(result)

def has_shorter_pattern(line):
    for min_length in range(1, len(line)):
        if all_equal_outer(min_length, line):
            return min_length
    return len(line)

def all_equal_outer(min_length, line):
    for offset in range(0, min_length):
        letter = line[offset]
        if all_equal(offset, line, min_length, letter) != True:
            return False
    return True

def all_equal(offset, line, min_length, letter):
    for index in range(0 + offset, len(line), min_length):
        if line[index] == "?":
            continue

        if letter == "?":
            letter = line[index]

        if letter != line[index] and line[index] != "?":
            return False

    return True



if __name__ == "__main__":
    part1()
    part2()