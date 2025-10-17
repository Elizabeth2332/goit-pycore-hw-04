def total_salary(path):
    try:
        total = 0
        count = 0

        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()  # remove spaces/newlines
                if not line:  # skip empty lines
                    continue
                name, salary = line.split(',')
                total += int(salary)
                count += 1

        average = total / count if count > 0 else 0
        return total, average

    except FileNotFoundError:
        print("Файл не знайдено. Перевірте шлях до файлу.")
        return 0, 0

total, average = total_salary("salary.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
