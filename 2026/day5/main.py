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
        results.add(parse_buttons(combination, 0))

    print(sum(results))

def part2():
    with open("input.txt", "r") as file:
        line = file.readline().split(" ")

    buttons = []
    for button in line:
        clean_button = button.replace("[", "").replace("]", "")
        buttons.append(clean_button)

    results = set()
    results.add(0)
    new_results = results.copy()

    while new_results:
        current_value = new_results.pop()
        for button in buttons:
            new_value = button_press(button, current_value)
            if new_value <= 9999 and new_value not in results:
                print(new_value)
                results.add(new_value)
                new_results.add(new_value)
            else:
                continue

    print(sum(results))

def parse_buttons(buttons, start_value):
    for button in buttons:
        start_value = button_press(button, start_value)
    return start_value

def button_press(button, start_value):
    if button.isdigit():
        if start_value == 0:
            start_value = int(button)
        else:
            start_value = start_value * 10 + int(button)
    elif button.startswith("*"):
        if start_value != 0:
            start_value *= int(button.replace("*", ""))
    elif button.startswith("/"):
        start_value //= int(button.replace("/", ""))
    elif button == "oct":
        start_value = int(format(start_value, 'o'))
    elif button == "bksp":
        start_value //= 10
    else:
        button = button.split("->")
        string_start = str(start_value)
        start_value = int(string_start.replace(button[0], button[1]))

    return start_value

if __name__ == "__main__":
    part1()
    part2()