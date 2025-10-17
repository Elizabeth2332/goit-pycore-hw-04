
def get_cats_info(path):
    cats = []
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:  # skip empty lines
                    continue

                cat_id, name, age = line.split(',')
                cat_info = {"id": cat_id, "name": name, "age": age}
                cats.append(cat_info)

        return cats

    except FileNotFoundError:
        print("Файл не знайдено. Перевірте шлях до файлу.")
        return []

cats_info = get_cats_info("cats.txt")
print(cats_info)
