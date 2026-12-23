# Специальный модуль для поиска площади круга, прямоугольника и треугольника
import math

# Площадь круга
def area_of_circle(r, type):
    r = int(r)
    match type:
        # Через радиус, диаметр и длину окружности
        case 'R':
            return [str(r**2) + 'π', r**2 * math.pi]
        case 'D':
            return [str((r / 2)**2) + 'π', (r / 2)**2 * math.pi]
        case 'C':
            return [str(r**2) + ' / (4π)', (r**2)/4 * math.pi]

#  Площадь прямоугольника
def area_of_rectangle(a, b):
    a, b = int(a), int(b)
    return a * b

# Площадь треугольника через высоту
def triangle_height(a, h):
    a, h = int(a), int(h)
    return (a * h) / 2

# Площадь треугольника через 3 стороны
def triangle_with_sides(a, b, f):
    a, b, f = int(a), int(b), int(f)
    p = (a + b + f) / 2
    return ((p * (p - a) * (p - b) * (p - f))**0.5)
