print("Программа классифицирует треугольник на основе длин его сторон \n")

side1, side2, side3 = map(float, input("Введите 3 стороны треугольника через пробел: ").split())

if side1 + side2 > side3 and side1 + side3 > side2 and side2 + side3 > side1:

    if side1 == side2 == side3:
        print("Треугольник равносторонний")
    elif side1 == side2 or side3 == side2 or side3 == side1:
        print("Треугольник равнобедренный")
    else:
        print("Треугольник разносторонний")

else:
    print("Треугольника не существует")