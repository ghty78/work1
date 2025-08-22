# try:
#     x = int(input("введите число:       "))
#     print(f"вы ввели:       {x}")
# except ValueError:
#     print("Пожалуйста, введите действительное число.")


# __________________________________

# try:
#     x = int("abs")
# except ValueError:
#     print("Ошибка: невозможно преобразовать строку в число.")

# ___________________________________



# try:
#     a = int(input("Введите первое число: "))
#     b = int(input("Введите второе число: "))
#     print("Результат деления:", a / b)

# except ZeroDivisionError:
#             print("Ошибка: невозможно делить на ноль.")
# except ValueError:
#             print("Ошибка: нужно ввести число.")



# try:
#     x = int(input("Введите число: "))
# except ValueError:
#     print("Ошибка")
# else:
#     print("Успешно введено число:", x)
# finally:
#     print("Работы программы завершены.")



# __________________________________________________________________________________________________________________________


# while True:

#   a = float(input("Первое число: "))
#   op = input("Операция (+ - * /): ")
#   b = float(input("Второе число: "))

#   if op == "+":
#     print(a + b)
#   elif op == "-":
#     print(a - b)
#   elif op == "*":
#     print(a * b)
#   elif op == "/":
#     print("Ошибка: деление на ноль" if b == 0 else a / b)
#   else:
#     print("Неизвестная операция")






import time

print("Привет! Я - калкулятор- бот.")
print("Доступные операции: + / - / * / %, history, exit")

while True:
    command = input("/n Введите команду: ")
    if  command == "exit":
         print("Выход из программы.")
         break

    elif command == "history":
         pass

    elif command in ["+", "-", "*", "/", "%"]:
        try:
             a = float(input("Введите первое число: "))
             b = float(input("Введите второе число: "))
             result = None





             if command == "+":
                  result = a + b
             elif command == "-":
                  result = a - b
             elif command == "*":
                  result = a * b
             elif command == "/":
                  result = "Ошибка: деление на ноль" if b == 0 else a / b
             elif command == "%":
                  result = "Ошибка: деление на ноль" if b == 0 else a % b





             print("Результат", result)

        except ZeroDivisionError:
            print("Ошибка: деление на ноль невозможно.")
        except ValueError:
             print("Ошибка: введите корректные числа.")

        else:
            print("Неизвестная команда. Пожалуйста, попробуйте еще раз.")          

     
          