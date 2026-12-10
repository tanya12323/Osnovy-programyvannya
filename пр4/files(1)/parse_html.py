from bs4 import BeautifulSoup

def parse_html(html):
    """beautifulsoup4: витягує текст усіх елементів <li> з HTML."""
    soup = BeautifulSoup(html, "html.parser")
    return [item.get_text(strip=True) for item in soup.find_all("li")]
