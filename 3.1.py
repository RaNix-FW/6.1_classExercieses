print("Эта программа определяет, сколько дней в выбранном месяце (год невисокосный)\n")
month = int(input("Введите номер любого месяца (от 1 до 12): "))

if month == 1 or month == 3 or month == 5 or month == 7 or month == 8 or month == 10 or month == 12:
    print("В вашем месяце 31 дней")
elif month == 4 or month == 6 or month == 9 or month == 11:
    print("В вашем месяце 30 дней")
elif month == 2:
    print("В вашем месяце 28 дней")

else:
    print("Введённые данные некоректны")