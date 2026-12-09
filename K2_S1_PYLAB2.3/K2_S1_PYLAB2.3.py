import logging
import csv
import json
import os


logging.basicConfig(
    filename='errors.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)


def get_extension(filepath):
    name, extension = os.path.splitext(filepath)
    return extension.lower()


def readcsvfile(filepath):
     with open(filepath, encoding="utf-8-sig") as file: 
       reader = csv.DictReader(file, delimiter=";")
       rows = []
       for row in reader:
           rows.append(dict(row))
     return rows


def readjsonfile(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def readfile(filepath: str):
    ext = get_extension(filepath)
    if ext == '.csv':
        return readcsvfile(filepath)
    elif ext == '.json':
        return readjsonfile(filepath)
    else:
        raise ValueError(
            f"Неподдерживаемый формат файла: '{ext}'. ")


def tryreadfile():
    filepath = input("Введите путь к файлу (.csv или .json): ").strip()

    try:
        data = readfile(filepath)
        if isinstance(data, list):
            count = len(data)
        else:
            count = 1
        print(f"\nФайл прочитан. Получено записей: {count}")
        return data

    except FileNotFoundError as e:
        msg = f"Файл не найден: {filepath}"
        print(f"{msg}")
        logging.error(f"{msg} | Детали: {e}")

    except PermissionError as e:
        msg = f"Нет прав на чтение файла: {filepath}"
        print(f"{msg}")
        logging.error(f"{msg} | Детали: {e}")

    except json.JSONDecodeError as e:
        msg = f"Неправильный формат JSON: {filepath}"
        print(f"{msg} (строка {e.lineno}, колонка {e.colno})")
        logging.error(f"{msg} | Детали: {e}")

    except csv.Error as e:
        msg = f"Ошибка формата CSV: {filepath}"
        print(f"{msg}")
        logging.error(f"{msg} | Детали: {e}")

    except ValueError as e:
        msg = f"Некорректные данные в файле: {filepath}"
        print(f"{msg}: {e}")
        logging.error(f"{msg} | Детали: {e}")

def main():
    while True:
        data = tryreadfile()

        if data is not None:
            if isinstance(data, list):
                preview = data 
            else:
                preview = [data]
            print("Записи:")
            for i, row in enumerate(preview, 1):
                print(f"  {i}. {row}")
            break

        answer = input("\nПопробовать снова?: ").strip().lower()
        if answer not in ('да', 'д', 'yes', 'y'):
            break


if __name__ == "__main__":
    main()
