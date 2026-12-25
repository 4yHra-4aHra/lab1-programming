import random


def create_numbers_file(filename="numbers.txt", count=10):
    """Создает файл со случайными числами."""
    numbers = [random.randint(1, 100) for _ in range(count)]
    with open(filename, "w", encoding="utf-8") as file:
        for num in numbers:
            file.write(f"{num}\n")
    print(f"Файл {filename} создан. Числа: {numbers}")


def process_numbers(input_file="numbers.txt", output_file="result.txt"):
    """Читает числа, находит сумму и среднее, записывает в result.txt."""
    try:
        with open(input_file, "r", encoding="utf-8") as file:
            numbers = [float(line.strip()) for line in file if line.strip()]

        if not numbers:
            print("Файл не содержит чисел.")
            return

        total_sum = sum(numbers)
        average = total_sum / len(numbers)

        with open(output_file, "w", encoding="utf-8") as file:
            file.write(f"Сумма чисел: {total_sum}\n")
            file.write(f"Среднее арифметическое: {average:.2f}\n")

        print(f"Результат успешно записан в {output_file}.")

    except FileNotFoundError:
        print(f"Ошибка: файл {input_file} не найден.")


if __name__ == "__main__":
    # Сначала создаем файл со случайными числами (если нужно)
    create_numbers_file()
    # Затем обрабатываем его
    process_numbers()
