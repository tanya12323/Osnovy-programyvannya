from fetch_data import fetch_data
from numpy_stats import numpy_stats
from pandas_table import pandas_table
from plot_chart import plot_chart
from rich_output import rich_output
from parse_html import parse_html
from make_image import make_image
from yaml_config import yaml_config
from progress_bar import progress_bar
from fake_people import fake_people
from json_save import json_save
from date_utils import date_utils
from math_utils import math_utils
from random_utils import random_utils
from hash_utils import hash_utils

def main():
    # --- вбудовані бібліотеки ---
    numbers = random_utils(10)
    print("Випадкові числа:", numbers)
    print("Дата та днів до Нового року:", date_utils())
    print("Математика:", math_utils(16))
    print("SHA-256:", hash_utils("Hello, World!"))

    # --- сторонні бібліотеки ---
    print("Статистика (numpy):", numpy_stats(numbers))

    people = fake_people(5)
    table = pandas_table(people)
    rich_output(table)

    print("Збережено JSON:", json_save(people))
    print("Збережено YAML:", yaml_config({"app": "lib_project", "people": len(people)}))

    html = "<ul><li>Python</li><li>Pandas</li><li>Rich</li></ul>"
    print("Елементи HTML:", parse_html(html))

    print("Діаграма:", plot_chart(numbers))
    print("Картинка:", make_image("Hello, Python!"))
    print("Сума (tqdm):", progress_bar())
    print("Запит (requests):", fetch_data())


if __name__ == "__main__":
    main()
