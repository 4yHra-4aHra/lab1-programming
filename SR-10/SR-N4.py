def filter_error_logs(input_file="SR-N4.txt", output_file="filtered.txt"):
    try:
        with open(input_file, "r", encoding="utf-8") as infile, \
             open(output_file, "w", encoding="utf-8") as outfile:
            
            error_count = 0
            for line in infile:
                if "ERROR" in line:
                    outfile.write(line)
                    error_count += 1

        print(f"Готово! Найдено строк с ERROR: {error_count}.")
        print(f"Отфильтрованные записи сохранены в {output_file}.")

    except FileNotFoundError:
        print(f"Ошибка: файл {input_file} не найден.")


if __name__ == "__main__":
    filter_error_logs()
