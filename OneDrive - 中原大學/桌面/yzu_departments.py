
import csv
import requests
from bs4 import BeautifulSoup

URL = "https://www.yzu.edu.tw/index.php/tw/academics"
OUTPUT = "yzu-departments.csv"

def main():
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(URL, headers=headers, timeout=20)
    response.raise_for_status()
    response.encoding = response.apparent_encoding

    soup = BeautifulSoup(response.text, "html.parser")

    rows = []
    seen = set()

    for heading in soup.find_all(["h2", "h3"]):
        college = heading.get_text(" ", strip=True)

        if "學院" not in college:
            continue

        node = heading
        while True:
            node = node.find_next()
            if node is None:
                break

            if node.name in ("h2", "h3"):
                break

            if node.name == "li":
                link = node.find("a")
                if link:
                    department = link.get_text(" ", strip=True)

                    if department and department != college:
                        item = (college, department)
                        if item not in seen:
                            seen.add(item)
                            rows.append(item)

    if not rows:
        raise RuntimeError("沒有抓到資料，請檢查網頁結構。")

    with open(OUTPUT, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(["學院", "科系"])
        writer.writerows(rows)

    print(f"成功匯出：{OUTPUT}")
    print(f"共整理 {len(rows)} 筆資料。")

if __name__ == "__main__":
    main()
