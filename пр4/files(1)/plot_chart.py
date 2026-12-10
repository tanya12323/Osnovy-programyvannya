import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

def plot_chart(values, filename="chart.png"):
    """matplotlib: малює стовпчикову діаграму й зберігає у файл."""
    plt.figure(figsize=(6, 4))
    plt.bar(range(len(values)), values, color="steelblue")
    plt.title("Випадкові числа")
    plt.xlabel("Індекс")
    plt.ylabel("Значення")
    plt.savefig(filename)
    plt.close()
    return filename
