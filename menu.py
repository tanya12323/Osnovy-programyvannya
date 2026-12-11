def read_number(prompt, minimum, maximum):
    while True:
        try:
            number = int(input(prompt))
            if not minimum <= number <= maximum:
                raise ValueError
        except ValueError:
            print(f"Введи ціле число від {minimum} до {maximum}.")
        else:
            return number


def choose_item(options, prompt, back_label="Назад"):
    print(f"0. {back_label}")
    for index, option in enumerate(options, start=1):
        print(f"{index}. {option}")

    number = read_number(prompt, 0, len(options))
    if number == 0:
        return None
    return number - 1