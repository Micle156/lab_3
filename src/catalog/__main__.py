from .models import Catalog, Classroom
from .errors import CatalogError

def print_help():
    print("""
Доступные команды
add <id> <name> <category> <year> <floor> <section>
get <id>
remove <id>
find_cat <category>
find_name <query>
len
save <path>
load <path>
help
exit
""")

def main():
    cat = Catalog()
    print("Введите 'help' для списка команд.")

    while True:
        try:
            line = input("> ").strip()
            if not line:
                continue
                
            parts = line.split()
            command = parts[0].lower()

            if command == "exit":
                break
                
            elif command == "help":
                print_help()

            elif command == "add":
                if len(parts) != 7:
                    print("Ошибка: нужно 6 аргументов")
                    continue
                obj = Classroom(
                    id=parts[1], name=parts[2], category=parts[3],
                    year=int(parts[4]), floor=int(parts[5]), section=parts[6]
                )
                cat.add(obj)

            elif command == "get":
                if len(parts) != 2:
                    print("Ошибка: нужно указать id")
                    continue
                obj = cat.get(parts[1])
                if obj:
                    print(f"Найдено {obj}")
                else:
                    print("Не найдено.")

            elif command == "remove":
                if len(parts) != 2:
                    print("Ошибка: нужно указать id")
                    continue
                cat.remove(parts[1])

            elif command == "find_cat":
                if len(parts) != 2:
                    print("Ошибка: нужно указать категорию")
                    continue
                result = cat.find_by_category(parts[1])
                print(f"Найдено {len(result)} аудиторий:")
                for r in result:
                    print(f" - {r}")

            elif command == "find_name":
                if len(parts) != 2:
                    print("Ошибка: нужно указать запрос")
                    continue
                result = cat.find_by_name(parts[1])
                print(f"Найдено {len(result)} аудиторий:")
                for r in result:
                    print(f" - {r}")

            elif command == "len":
                print(f"Всего аудиторий {len(cat)}")

            elif command == "save":
                if len(parts) != 2:
                    print("Ошибка: укажите путь к JOSN-файлу")
                    continue
                cat.save(parts[1])

            elif command == "load":
                if len(parts) != 2:
                    print("Ошибка: укажите путь к JSON-файлу")
                    continue
                cat.load(parts[1])

            else:
                print(f"Неизвестная команда: {command}")

        except CatalogError as e:
            print(f"Ошибка каталога: {e}")
        except ValueError as e:
            print(f"Ошибка формата данных: {e}")
        except Exception:
            print(f"Непредвиденная ошибка")

if __name__ == "__main__":
    main()