def analyze_numbers(filename: str) -> None:
    """
    Читает файл с числами (по одному на строку) и вычисляет:
    сумму, среднее арифметическое и максимум.
    """
    numbers = []

    # Открываем файл и обрабатываем возможные ошибки
    try:
        with open(filename, "r", encoding="utf-8") as file:
            # Перебираем строки с сохранением их номеров
            for line_num, line in enumerate(file, 1):
                # Убираем пробелы и переносы строк по краям
                cleaned_line = line.strip()

                # Пропускаем пустые строки, если они есть
                if not cleaned_line:
                    continue

                try:
                    # Преобразуем строку в число (float подходит для целых и дробных)
                    number = float(cleaned_line)
                    numbers.append(number)
                except ValueError:
                    # Если встретилась не цифра — предупреждаем и пропускаем
                    print(
                        f"Предупреждение: строка {line_num} "
                        f"('{cleaned_line}') не является числом или пропущена."
                    )

    except FileNotFoundError:
        print(f"Ошибка: файл '{filename}' не найден!")
        return
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return

    # Проверяем, что в файле нашлось хотя бы одно число
    if not numbers:
        print("В файле нет корректных чисел для обработки.")
        return

    # Выполняем вычисления
    total_sum = sum(numbers)
    average = total_sum / len(numbers)
    maximum = max(numbers)

    # Выводим результаты на экран
    print(f"--- Результаты для файла '{filename}' ---")
    print(f"Количество чисел: {len(numbers)}")
    print(f"Сумма:            {total_sum:g}")
    print(f"Среднее:          {average:.2f}")
    print(f"Максимум:         {maximum:g}")


# Точка входа: запускаем функцию для файла numbers.txt
if __name__ == "__main__":
    print('')
    data_filename = "N2.txt"
    analyze_numbers(data_filename)
