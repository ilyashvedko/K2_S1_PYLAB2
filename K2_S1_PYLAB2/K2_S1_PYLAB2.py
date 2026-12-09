import csv

def read_students(filename):
   
    try:
        file = open(filename, encoding="utf-8-sig")
    except FileNotFoundError:
        raise FileNotFoundError(f"Файл '{filename}' не найден.")
    except PermissionError:
        raise PermissionError(f"Нет доступа к файлу '{filename}'.")
    students = []
    with file:
        reader = csv.DictReader(file, delimiter=";")
        for num,row in enumerate(reader, start=2):
            try:
                students.append({
                    "Имя": row["Имя"].strip(),
                    "Фамилия": row["Фамилия"].strip(),
                    "Возраст": int(row["Возраст"]),
                    "Группа": row["Группа"].strip(),
                    "Средний балл": float(row["Средний балл"].replace(",", ".")),
                })
            except (ValueError, KeyError, AttributeError) as e:
                print(f"Error.Пропущена строка {num}: некорректные данные ({e})")

    if len(students) == 0:
        raise ValueError("Файл не содержит корректных данных.")

    return students

def sortbygrade(students):
    print("\n1.Студенты по среднему баллу:")
    for s in sorted(students, key=lambda x: x["Средний балл"], reverse=True):
        print(f"{s['Фамилия']} {s['Имя']} — {s['Средний балл']}")

def averageagebygroup(students):
    print("\n2.Средний возраст по группам:")
    groups = {}
    for s in students:
        groups.setdefault(s["Группа"], []).append(s["Возраст"])

    for group in sorted(groups):
        ages = groups[group]
        average = sum(ages) / len(ages)
        print(f"{group} - {average} лет")


def filterbythreshold(students, threshold):
    print(f"\n3.Студенты с баллом выше {threshold}:")
    found = []
    for student in students:
        if student["Средний балл"] > threshold:
            found.append(student)

    if len(found) == 0:
        print("Таких нету.")
    else:
        for s in sorted(found, key=lambda x: x["Средний балл"], reverse=True):
            print(f"{s['Фамилия']} {s['Имя']} — {s['Средний балл']}")

def main():
    filename = "students.csv"

    try:
        students = read_students(filename)
        sortbygrade(students)
        averageagebygroup(students)

        while True:
            try:
                threshold = float(input("\nВведите порог среднего балла: "))
                break
            except ValueError:
                print("Error.Нужно ввести число, попробуйте снова.")

        filterbythreshold(students, threshold)

    except FileNotFoundError as e:
        print(f"Ошибка: {e}")
    except PermissionError as e:
        print(f"Ошибка доступа: {e}")
    except ValueError as e:
        print(f"Ошибка формата данных: {e}")
    except Exception as e:
        print(f"Непредвиденная ошибка: {e}")

if __name__ == "__main__":
    main()
