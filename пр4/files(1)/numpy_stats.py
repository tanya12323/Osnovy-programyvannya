import numpy as np

def numpy_stats(numbers):
    """numpy: рахує базову статистику списку чисел."""
    arr = np.array(numbers)
    return {
        "mean": float(arr.mean()),
        "std": float(arr.std()),
        "min": float(arr.min()),
        "max": float(arr.max()),
    }
