import csv
import pandas as pd

products = [
    {
        "name": "ASUS 華碩 Ascent GX10 桌上型AI超級電腦(GB10/128G/4TB/AX/DTPM)",
        "price": "$275,000",
        "image_url": "https://img.pchome.com.tw/cs/items/DSAANTA900KKHJ6/000001_1796822614.jpg?width=480",
        "product_url": "https://24h.pchome.com.tw/prod/DSAANT-A900KKHJ6",
    },
    {
        "name": "Micron 美光 Crucial DDR5 5600 16GB 桌上型記憶體 (工業泡殼包裝)",
        "price": "$7,911",
        "image_url": "https://img.pchome.com.tw/cs/items/DRACFYA900JJREB/000001_1789469595.jpg?width=480",
        "product_url": "https://24h.pchome.com.tw/prod/DRACFY-A900JJREB",
    },
    {
        "name": "〈鈔省價〉Synology DS925+ 4Bay NAS+HAT3310 PLUS 12TB NAS硬碟(X4)",
        "price": "$104,188",
        "image_url": "https://img.pchome.com.tw/cs/items/DRAGDZA900KPZ9G/000001_1795066910.jpg?width=480",
        "product_url": "https://24h.pchome.com.tw/prod/DRAGDZ-A900KPZ9G",
    },
    {
        "name": "Transcend 創見 StoreJet25 M3C 4TB Type C 2.5吋行動硬碟-太空灰 (TS4TSJ25M3C)",
        "price": "$9,999",
        "image_url": "https://img.pchome.com.tw/cs/items/DGBN51A900AWRPD/000007_1615975520.jpg?width=480",
        "product_url": "https://24h.pchome.com.tw/prod/DGBN51-A900AWRPD",
    },
    {
        "name": "Intel Core Ultra 7 270K Plus 24核24緒 另加NPU 的 AI 處理器",
        "price": "$11,400",
        "image_url": "https://img.pchome.com.tw/cs/items/DRAI79A900JUQZM/000001_1774521024.jpg?width=480",
        "product_url": "https://24h.pchome.com.tw/prod/DRAI79-A900JUQZM",
    },
    {
        "name": "【Seagate 希捷】IronWolf 4TB NAS硬碟 ST4000VN006",
        "price": "$6,999",
        "image_url": "https://img.pchome.com.tw/cs/items/DCBE21A900F34Z0/000001_1796862029.jpg?width=480",
        "product_url": "https://24h.pchome.com.tw/prod/DCBE21-A900F34Z0",
    },
    {
        "name": "SanDisk 512GB 512G microSDXC【190MB/s Extreme】4K U3 A2 手機記憶卡",
        "price": "$3,650",
        "image_url": "https://img.pchome.com.tw/cs/items/DSBC0VA900GR3HH/000001_1780596320.jpg?width=480",
        "product_url": "https://24h.pchome.com.tw/prod/DSBC0V-A900GR3HH",
    },
    {
        "name": "Micron 美光 Crucial PRO DDR5 6400 64G(32G*2)(白散熱片)超頻桌上型記憶體",
        "price": "$34,199",
        "image_url": "https://img.pchome.com.tw/cs/items/DRACFYA900JNX73/000001_1768986690.jpg?width=480",
        "product_url": "https://24h.pchome.com.tw/prod/DRACFY-A900JNX73",
    },
    {
        "name": "WD 威騰 20TB 3.5吋 7200轉 企業級資料中心硬碟《金標》(WD203KRYZ-5Y)",
        "price": "$44,790",
        "image_url": "https://img.pchome.com.tw/cs/items/DRABAAA900JVXQT/000001_1780660902.jpg?width=480",
        "product_url": "https://24h.pchome.com.tw/prod/DRABAA-A900JVXQT",
    },
    {
        "name": "AMD Ryzen 7 9800X3D 8核/16緒 處理器《4.7GHz/104M/120W/AM5》",
        "price": "$15,000",
        "image_url": "https://img.pchome.com.tw/cs/items/DSBC0BA900I22UP/000001_1794980550.jpg?width=480",
        "product_url": "https://24h.pchome.com.tw/prod/DSBC0B-A900I22UP",
    },
]

# Xuất CSV (utf-8-sig để Excel mở không lỗi font)
with open("pchome-top10.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "price", "image_url", "product_url"])
    writer.writeheader()
    writer.writerows(products)

# Xuất Excel (.xlsx)
df = pd.DataFrame(products)
df.to_excel("pchome_top10.xlsx", index=False)

print("Xong: pchome-top10.csv và pchome_top10.xlsx")