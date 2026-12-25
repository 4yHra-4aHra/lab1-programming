def read_notes(filename="SR-N1.txt"):
    """Функция чтения файла и вывода всех записей на экран."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
            print("\n--- Все записи в файле notes.txt ---")
            if content:
                print(content.strip())
            else:
                print("(Файл пуст)")
            print("------------------------------------")
    except FileNotFoundError:
        print(f"Файл {filename} еще не создан.")


def main():
    filename = "SR-N1.txt"
    print("Вводите строки для сохранения в файл")
    print("Чтобы закончить ввод и прочитать файл, просто нажмите Enter на пустой строке.\n")

    while True:
        line = input("Введите текст: ")
        if line == "":
            break
        # Режим добавления 'a'
        with open(filename, "a", encoding="utf-8") as file:
            file.write(line + "\n")

    # Чтение и вывод всех записей
    read_notes(filename)


if __name__ == "__main__":
    main()
