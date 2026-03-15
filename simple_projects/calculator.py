if __name__ == '__main__':
    while True:
        try:
            operation_text = (
                "Введите номер операции:\n"
                "0 - выход из приложения\n"
                "1 - сумма\n"
                "2 - разность\n"
                "3 - произведение\n"
                "4 - частное\n"
                ">>> "
            )

            operation = int(input(operation_text))

            if operation == 5:
                print("Завершение работы...")
                break
            elif operation < 0 or operation > 4:
                print("Ошибка: Такой операции не существует!")
                continue

            num_1 = int(input('Введите первое число: '))
            num_2 = int(input('Введите второе число: '))

            match operation:
                case 1:
                    print(f'Сумма: {num_1 + num_2}')
                case 2:
                    print(f'Разность: {num_1 - num_2}')
                case 3:
                    print(f'Произведение: {num_1 * num_2}')
                case 4:
                    print(f'Частное: {num_1 / num_2}')

        except ValueError:
            print("Ошибка: Неверный тип данных!")
        except ZeroDivisionError:
            print("Ошибка: На ноль делить нельзя!")
        except Exception as ex:
            print(f"Возникла непредвиденная ошибка: {ex}")
        finally:
            print('=' * 40)
