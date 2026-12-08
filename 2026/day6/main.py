def part1():
    with open("input.txt", "r") as file:
        lines = file.readlines()

    result = {}

    for line in lines:
        num, csv_line = line.strip().split("-")
        csv_line = set(csv_line.split(","))

        result.setdefault(num, set()).update(csv_line)
        for value in csv_line:
            result.setdefault(value, set()).update(set(num))

if __name__ == "__main__":
    part1()