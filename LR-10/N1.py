def filter_errors(filename: str) -> None:
    # Обрабатываем возможную ошибку отсутствия файла
    try:
        # Открываем файл только для чтения в кодировке UTF-8
        with open(filename, "r", encoding="utf-8") as file:
            # Перебираем строки файла, начиная нумерацию с 1
            for line_num, line in enumerate(file, 1):
                # Проверяем, содержит ли строка слово "ERROR"
                if "ERROR" in line:
                    # Выводим номер строки и её содержимое без лишних пробелов и переносов
                    print(f"Строка {line_num}: {line.strip()}")
    # Если файл не найден, выводим сообщение об этом
    except FileNotFoundError:
        print(f"Файл {filename} не найден!")


# Использование
filter_errors("N1.log")
