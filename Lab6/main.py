from decorator import to_string


@to_string
def add(a, b):
    return a + b


result = add(15, 16)
print("Результат:", result)
print("Тип даних:", type(result))
