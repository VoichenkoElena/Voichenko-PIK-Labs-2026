import requests
from bs4 import BeautifulSoup
import pandas as pd
import re
import time

url = "https://en.wikipedia.org/wiki/List_of_tallest_buildings"
headers = {"User-Agent": "Mozilla/5.0 (Student Lab; educational purpose)"}

print("Запрос к Википедии...")
response = requests.get(url, headers=headers, timeout=15)
response.raise_for_status()
response.encoding = "utf-8"
time.sleep(1)

soup = BeautifulSoup(response.text, "html.parser")

def clean_text(text):
    text = re.sub(r"\[.*?\]", "", text)
    return text.strip().replace("\xa0", " ")

def parse_table(table):
    """Функция для парсинга одной таблицы (чтобы не дублировать код)"""
    rows = table.find_all("tr")
    if not rows: return []
    
    data = []
    headers_row = rows[0].find_all(["th", "td"])
    col_indices = {}
    for i, th in enumerate(headers_row):
        text = clean_text(th.text).lower()
        if "building" in text or "name" in text: col_indices["name"] = i
        elif "height" in text: col_indices["height"] = i
        elif "floors" in text: col_indices["floors"] = i
        elif "city" in text: col_indices["city"] = i
        elif "country" in text: col_indices["country"] = i
        elif "year" in text: col_indices["year"] = i

    if "name" not in col_indices or "height" not in col_indices:
        return []

    for row in rows[2:]:
        cols = row.find_all(["td", "th"])
        if len(cols) < 5: continue
        try:
            name = clean_text(cols[col_indices["name"]].text)
            if not name or name == "—": continue
            
            height_text = clean_text(cols[col_indices["height"]].text)
            height_match = re.search(r"[\d.]+", height_text)
            height_m = float(height_match.group()) if height_match else None
            
            floors_text = clean_text(cols[col_indices.get("floors", 0)].text) if "floors" in col_indices else ""
            floors_match = re.search(r"\d+", floors_text)
            floors = int(floors_match.group()) if floors_match else None
            
            city = clean_text(cols[col_indices.get("city", 0)].text) if "city" in col_indices else ""
            country = clean_text(cols[col_indices.get("country", 0)].text) if "country" in col_indices else ""
            
            year_text = clean_text(cols[col_indices.get("year", 0)].text) if "year" in col_indices else ""
            year_match = re.search(r"\d{4}", year_text)
            year = int(year_match.group()) if year_match else None

            if height_m and name:
                data.append({
                    "name": name, "height_m": height_m, "floors": floors,
                    "city": city, "country": country, "year": year,
                    "name_length": len(name)
                })
        except Exception:
            continue
    return data

tables = soup.find_all("table", class_="wikitable")
all_data = []

for table in tables:
    if "Height" in table.text and "Building" in table.text:
        print("Найдена подходящая таблица. Парсим...")
        table_data = parse_table(table)
        all_data.extend(table_data)

df = pd.DataFrame(all_data)
df = df.drop_duplicates(subset=['name']) 
df.to_csv("dataset.csv", index=False, encoding="utf-8")

print(f"Собрано {len(df)} записей. Файл dataset.csv сохранен.")