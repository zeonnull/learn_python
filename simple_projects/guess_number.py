from random import randint

if __name__ == '__main__':
    while True:
        try:
            start = int(input('Введите нижнюю границу: '))
            end = int(input('Введите верхнюю границу: '))
            if start > end: start, end = end, start

            hidden_number = randint(start, end)

            while True:
                number = int(input('Какое число я загадал?\n'))
                if number == hidden_number:
                    print('Ты угадал!')
                    break
                elif number > hidden_number:
                    print('Загаданное число меньше.')
                elif number < hidden_number:
                    print('Загаданное число больше.')
        except ValueError as ex:
            print("Неверный тип данных!")
        except Exception as ex:
            print(type(ex))
        finally:
            print("=" * 50)

        choose = int(input('Желаете сыграть заново? 1 - да, 0 - нет\n'))
        while choose != 0 and choose != 1:
            print('Неверный ответ.')
            choose = int(input('Желаете сыграть заново? 1 - да, 0 - нет\n'))

        if not choose: break