import requests
from datetime import datetime, timedelta
import json

# Дати попереднього тижня
end_date = datetime.now() - timedelta(days=1)
start_date = end_date - timedelta(days=6)

start_str = start_date.strftime("%Y%m%d")
end_str = end_date.strftime("%Y%m%d")

url = "https://bank.gov.ua/NBU_Exchange/exchange_site"

params = {
    "start": start_str,
    "end": end_str,
    "valcode": "USD",
    "sort": "exchangedate",
    "order": "desc",
    "json": ""
}

response = requests.get(url, params=params)

if response.status_code == 200:
    data = response.json()

    print("Курс USD за попередній тиждень:\n")
    for item in data:
        print(f"{item['exchangedate']} — {item['rate']} грн")

    with open("response.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    print("\nДані збережено у response.json")
else:
    print("Помилка:", response.status_code)