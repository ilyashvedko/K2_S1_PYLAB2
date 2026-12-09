import csv
import json
import xml.etree.ElementTree as ET

def read_students(filename):
    with open(filename, encoding="utf-8-sig") as file: 
       reader = csv.DictReader(file, delimiter=";")
       rows = []
       for row in reader:
           rows.append(dict(row))
    return rows

def write_json(data, filepath):
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except PermissionError:
        raise PermissionError(f"Нет доступа к файлу '{filepath}'.")

def write_xml(data, filepath):
    try:
        root = ET.Element('data')
        for row in data:
            row_el = ET.SubElement(root, "row")
            for key, value in row.items():
                field_el = ET.SubElement(row_el, "field")
                field_el.set("name", str(key))
                field_el.text = "" if value is None else str(value)
        tree = ET.ElementTree(root)
        ET.indent(tree, space=' ')
        tree.write(filepath, encoding='utf-8', xml_declaration=True)
    except PermissionError:
        raise PermissionError(f"Нет доступа к файлу '{filepath}'.")

readers = {'csv': read_students}
writers = {'json': write_json, 'xml': write_xml}


def menu(title, choose):
    print('\n' + title)
    for i, chs in enumerate(choose, 1):
        print(f' {i}) {chs}')
    while True:
        choice = input("Ваш выбор: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(choose):
            return choose[int(choice) - 1]
        print('Ошибка')

def main():
    input_path = input('Путь к входному файлу: ').strip()

    formats = ['csv', 'json', 'xml']
    output_format = menu('В какой формат сохранить?', formats)

    try:
        data = readers['csv'](input_path)
    except FileNotFoundError as e:
        print(f"Ошибка: {e}")
        return
    except PermissionError as e:
        print(f"Ошибка доступа: {e}")
        return
    except (ValueError) as e:
        print(f"Ошибка формата данных: {e}")
        return
    except Exception as e:
        print(f"Непредвиденная ошибка: {e}")
        return

    default_out = f'data.{output_format}'
    output_path = input(f'Путь к выходному файлу [{default_out}]: ').strip() or default_out

    try:
        if output_format == "json":
            write_json(data, output_path)
        else:
            write_xml(data, output_path)
        print(f"{len(data)} записей сохранено в {output_path}")
    except Exception as e:
        print(f'Ошибка записи: {e}')

if __name__ == "__main__":
    main()