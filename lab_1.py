import requests
from bs4 import BeautifulSoup

url = 'https://omgtu.ru/general_information/the-structure/the-department-of-university.php'

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

response = requests.get(url, headers=headers)
response.encoding = response.apparent_encoding
soup = BeautifulSoup(response.text, 'html.parser')

# Расширенный список стоп-слов
stop_words = {
    'moodle', 'info@', 'mfc@', 'pk@', 'mail.ru', 'абитуриент', 'заочное', 'очное', 'юридическ'
}

departments = []
for a in soup.find_all('a', href=True):
    text = a.get_text(strip=True).lower()

    if (len(text) > 10 and
            'department' in a['href'] and
            not any(stop_word in text for stop_word in stop_words)):
        original_text = a.get_text(strip=True)
        departments.append(original_text)

departments = sorted(list(set(departments)))

print("Кафедры университета")
print("-" * 30)
for dept in departments:
    print(dept)

with open('кафедры.txt', 'w', encoding='utf-8-sig') as f:
    f.write("Кафедры университета\n")
    f.write("-" * 30 + "\n")
    for dept in departments:
        f.write(dept + "\n")

print(f"\nСохранено {len(departments)} кафедр")
