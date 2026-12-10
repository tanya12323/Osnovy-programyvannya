import pandas as pd

def pandas_table(people):
    """pandas: створює таблицю з людей і сортує за віком."""
    df = pd.DataFrame(people)
    return df.sort_values("age").reset_index(drop=True)
