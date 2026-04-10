import random
from time import sleep
import requests
from bs4 import BeautifulSoup
import json
import csv

# url = 'https://health-diet.ru/table_calorie'
headers = {
    "Accept": "*/*",
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36"
}

# request = requests.get(url, headers=headers)
# src = request.text

# with open("index.html", "w") as file:
#     file.write(src)

# ===========================================

# with open("index.html") as file:
#     src = file.read()

# soup = BeautifulSoup(src, 'lxml')
# all_products_links = soup.find_all(class_="mzr-tc-group-item-href")

# all_categories_dict = {}
# for i in all_products_links:
#     i_text = i.text
#     i_link = "https://health-diet.ru" + i.get('href')

#     all_categories_dict[i_text] = i_link

# with open("all_categories_dict.json", "w") as file:
#     json.dump(all_categories_dict, file, indent=4, ensure_ascii=False)

# =============================

with open("all_categories_dict.json") as file:
    all_categories = json.load(file)

iteration_count = int(len(all_categories)) - 1
count = 0
print(f"Total iterations: {iteration_count}")

for category_name, category_link in all_categories.items():
    rep = [',', ' ', '-', "'"]
    for item in rep:
        if item in category_name:
            category_name = category_name.replace(item, "_")
    
    request = requests.get(url=category_link, headers=headers)
    src = request.text

    with open(f"data/{count}_{category_name}.html", "w") as file:
        file.write(src)

    with open(f"data/{count}_{category_name}.html") as file:
        src = file.read()

    soup = BeautifulSoup(src, 'lxml')


    alert_block = soup.find(class_="uk-alert-danger")
    if alert_block is not None:
        continue


    # Collecting table headers
    table_head = soup.find(class_="mzr-tc-group-table").find("tr").find_all("th")
    product = table_head[0].text
    calories = table_head[1].text
    proteins = table_head[2].text
    fats = table_head[3].text
    carbohydrates = table_head[4].text
    
    with open(f"data/{count}_{category_name}.csv", "w", encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(
            (
                product,
                calories,
                proteins,
                fats,
                carbohydrates
            )
        )

    # Collecting product data
    products_data = soup.find(class_="mzr-tc-group-table").find("tbody").find_all("tr")

    product_info = []
    for i in products_data:
        product_tds = i.find_all("td")

        title = product_tds[0].find("a").text
        calories = product_tds[1].text
        proteins = product_tds[2].text
        fats = product_tds[3].text
        carbohydrates = product_tds[4].text

        product_info.append(
            {
                "Title": title,
                "Calories": calories,
                "Proteins": proteins,
                "Fats": fats,
                "Carbohydrates": carbohydrates
            }
        )

        with open(f"data/{count}_{category_name}.csv", "a", encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(
                (
                    title,
                    calories,
                    proteins,
                    fats,
                    carbohydrates
                )
            )

    with open(f"data/{count}_{category_name}.json", "a", encoding="utf-8") as file:
        json.dump(product_info, file, indent=4, ensure_ascii=False)

    count += 1
    print(f"[{count}] - iteration. The {category_name} is wrote...")
    iteration_count = iteration_count - 1 
    if iteration_count == 0:
        print('Completed!')
        break

    print(f"[{iteration_count}] - iteration left...")
    sleep(random.randrange(1, 3))