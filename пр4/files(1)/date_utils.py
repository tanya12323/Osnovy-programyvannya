from datetime import datetime

def date_utils():
    """datetime (вбудована): поточний час і кількість днів до Нового року."""
    now = datetime.now()
    new_year = datetime(now.year + 1, 1, 1)
    return now.strftime("%d.%m.%Y %H:%M:%S"), (new_year - now).days
