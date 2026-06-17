from urllib.request import urlopen
import re


def decode_secret_message():
    url = "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"

    html = urlopen(url).read().decode("utf-8")

    rows = re.findall(r"<tr.*?>(.*?)</tr>", html, re.DOTALL)

    points = []

    for row in rows:
        cols = re.findall(r"<t[dh].*?>(.*?)</t[dh]>", row, re.DOTALL)

        if len(cols) < 3:
            continue

        cols = [re.sub(r"<.*?>", "", c).strip() for c in cols]

        try:
            x = int(cols[0])
            char = cols[1]
            y = int(cols[2])
            points.append((x, y, char))
        except:
            pass

    max_x = max(x for x, _, _ in points)
    max_y = max(y for _, y, _ in points)

    grid = [[" " for _ in range(max_x + 1)]
            for _ in range(max_y + 1)]

    for x, y, char in points:
        grid[y][x] = char

    for row in grid:
        print("".join(row))


decode_secret_message()
