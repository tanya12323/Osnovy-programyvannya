from tqdm import tqdm

def progress_bar(steps=1000000):
    """tqdm: показує індикатор прогресу під час підрахунку суми."""
    total = 0
    for number in tqdm(range(steps), desc="Підрахунок"):
        total += number
    return total
