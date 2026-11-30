first_number = float(input("Первое число: "))
operation = input("Операция (+, -, *, /): ")
second_number = float(input("Второе число: "))

if operation == "+":
    print("Результат:", first_number + second_number)
elif operation == "-":
    print("Результат:", first_number - second_number)
elif operation == "*":
    print("Результат:", first_number * second_number)
elif operation == "/":
    if second_number == 0:
        print("На ноль делить нельзя")
    else:
        print("Результат:", first_number / second_number)
else:
    print("Неизвестная операция")
