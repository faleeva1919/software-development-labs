a = float(input('Введите первое число: '))
b = float(input('Введите второе число: '))
operation = input('Введите операцию (+, -, *, /): ')

if operation == '+':
    print(f'Результат: {a + b:.2f}')
elif operation == '-':
    print(f'Результат: {a - b:.2f}')
elif operation == '*':
    print(f'Результат: {a * b:.2f}')
elif operation == '/':
    if b == 0:
        print('Деление на ноль запрещено')
    else:
        print(f'Результат: {a / b:.2f}')
else:
    print('Неизвестная операция')
