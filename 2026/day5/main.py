from itertools import product

def part1():
    with open("input.txt", "r") as file:
        line = file.readline().split(" ")

    buttons = []
    for button in line:
        clean_button = button.replace("[", "").replace("]", "")
        buttons.append(clean_button)

    combos = [list(c) for r in range(1, 4) for c in product(buttons, repeat=r)]

    results = set()
    for combination in combos:
        print(combination)
        results.add(parse_buttons(combination))
        print(parse_buttons(combination))

    print(sum(results))

def parse_buttons(buttons):
    start = 0
    for clean_button in buttons:
        if clean_button.isdigit():
            if start == 0:
                start = int(clean_button)
            else:
                start = start * 10 + int(clean_button)
        elif clean_button.startswith("*"):
            if start != 0:
                start *= int(clean_button.replace("*", ""))
        elif clean_button.startswith("/"):
            start //= int(clean_button.replace("/", ""))
        elif clean_button == "oct":
            start = int(format(start, 'o'))
        elif clean_button == "bksp":
            start //= 10
        else:
            clean_button = clean_button.split("->")
            string_start = str(start)
            start = int(string_start.replace(clean_button[0], clean_button[1]))

    return start

if __name__ == "__main__":
    part1()