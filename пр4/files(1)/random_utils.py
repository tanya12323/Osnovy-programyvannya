import random

def random_utils(count=10):
    """random (вбудована): генерує список випадкових чисел."""
    return [random.randint(1, 100) for _ in range(count)]
