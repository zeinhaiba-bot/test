def determine_triangle_type(a, b, c):
    # Проверка что стороны положительные
    if a <= 0 or b <= 0 or c <= 0:
        return "Ошибка: стороны должны быть положительными числами"

    # Проверка что треугольник существует (неравенство треугольника)
    if a + b <= c or a + c <= b or b + c <= a:
        return "Ошибка: треугольник с такими сторонами не существует"

    # Определение вида треугольника
    if a == b == c:
        return "Равносторонний"
    elif a == b or b == c or a == c:
        return "Равнобедренный"
    else:
        return "Разносторонний"


def main():
    print("Введите длины трёх сторон треугольника:")
    try:
        a = float(input("Сторона a: "))
        b = float(input("Сторона b: "))
        c = float(input("Сторона c: "))
    except ValueError:
        print("Ошибка: введите числа")
        return

    result = determine_triangle_type(a, b, c)
    print(f"Вид треугольника: {result}")


if __name__ == "__main__":
    main()