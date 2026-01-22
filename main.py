import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

target_url = "https://www.leagueofgraphs.com/"
found_links = set()

headers = {
    "User-Agent": "Mozilla/5.0"
}

def make_request(url):
    response = requests.get(url, headers=headers, timeout=5)
    soup = BeautifulSoup(response.text, "html.parser")
    return soup

def crawler(url):
    if url in found_links:
        return

    found_links.add(url)
    print(url)

    soup = make_request(url)

    for link in soup.find_all("a"):
        href = link.get("href")
        if not href:
            continue

        full_url = urljoin(url, href)

        if full_url.startswith(target_url):
            crawler(full_url)

crawler(target_url)
