import requests

def fetch_data(url="https://api.github.com"):
    """requests: робить HTTP-запит і повертає статус та розмір відповіді."""
    try:
        response = requests.get(url, timeout=10)
        return response.status_code, len(response.text)
    except requests.RequestException as error:
        return None, str(error)
