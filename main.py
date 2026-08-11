from pprint import pprint

import requests
from bs4 import BeautifulSoup


URL= "https://www.empireonline.com/movies/features/best-movies-2/"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                   "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
}

response = requests.get(URL, headers=headers)
response.raise_for_status()
website_html = response.text

soup = BeautifulSoup(website_html, "html.parser")
#print(soup.prettify())   # sanity-check what you actually got back
strong_tags = soup.find_all("strong")

# for tag in strong_tags:
#     text = tag.get_text(strip=True)
#
#     # Filter out labels like "Directors:" or "Starring:"
#     # Only print strings that contain a 4-digit year in parentheses
#     if "(" in text and ")" in text:
#         print(text)

titles = [
    tag.get_text(strip=True)
    for tag in soup.find_all("strong")
    if "(" in tag.get_text()
]

print("\n".join(titles[::-1]))

# Open movies.txt in write mode ('w') and write the joined string
with open("movies.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(titles[::-1]))