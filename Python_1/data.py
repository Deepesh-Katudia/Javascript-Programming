import requests
from bs4 import BeautifulSoup

def decode_message(url):
    page = requests.get(url)
    page.encoding = "utf-8"
    soup = BeautifulSoup(page.text, "html.parser")
    rows = soup.find_all("tr")

    points = {}
    width = 0
    height = 0

    for row in rows[1:]:
        cols = row.find_all("td")
        x = int(cols[0].text)
        y = int(cols[2].text)
        points[(x, y)] = cols[1].text

        if x > width:
            width = x
        if y > height:
            height = y

    for y in range(height, -1, -1):
        line = ""
        for x in range(width + 1):
            if (x, y) in points:
                line += points[(x, y)]
            else:
                line += " "
        print(line)


decode_message("https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub")