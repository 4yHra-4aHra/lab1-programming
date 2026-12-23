from square_module import *

print('У какой фигуры вы хотите найти площадь?\n1. Круг')
type = input('2. Прямоугольник\n3. Треугольник\n-> ')
match type:
    case '1':
        print('Через что вы хотите найти площадь?\n1. Радиус')
        type_of_area = input('2. Диаметр\n3. Длину окружности\n-> ')
        match type_of_area:
            case '1':
                r = input('Введите радиус: ')
                rad = area_of_circle(r, 'R')
                print(f"Площадь круга с 'π': {rad[0]}")
                print(f'Примерное значение: {(rad[1]):2f}')
            case '2':
                D = input('Введите диаметр: ')
                rad = area_of_circle(D, 'D')
                print(f"Площадь круга с 'π': {rad[0]}")
                print(f'Примерное значение: {(rad[1]):2f}')
            case '3':
                C = input('Введите длину окружности: ')
                rad = area_of_circle(C, 'C')
                print(f"Площадь круга с 'π': {rad[0]}")
                print(f'Примерное значение: {(rad[1]):2f}')
            case _:
                print('Вы ввели что-то не то!')
    case '2':
        a = input('Введите 1 сторону: ')
        b = input('Введите 2 сторону: ')
        rad = area_of_rectangle(a, b)
        print(f'Площадь прямоугольника: {rad}')
    case '3':
        print('Через что вы хотите найти площадь?\n1. Основание и высота')
        type_of_area = input('2. 3 стороны\n-> ')
        match type_of_area:
            case '1':
                a = input('Введите основание: ')
                h = input('Введите высоту: ')
                print(triangle_height(a, h))
            case '2':
                a = input('Введите 1 сторону: ')
                b = input('Введите 2 сторону: ')
                c = input('Введите 3 сторону: ')
                print(f'{triangle_with_sides(a, b, c):2f}')
            case _:
                print('Вы ввели что-то не то!')
    case _:
        print('Вы ввели что-то не то!')
