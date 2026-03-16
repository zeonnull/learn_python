from datetime import datetime
from random import randint

def generate_password(size: int, letters_exists: int, digits_exists: int, specials_exists: int):
    if not (letters_exists or digits_exists or specials_exists):
        raise Exception('Ваш пароль состоит из ничего! Включите в него хотя бы одну группу символов из трёх.')

    letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    digits = "0123456789"
    specials = "!@#$%^&*()-_=+[]{};:'\",.<>/?\\|`~"
    symbols = ""
    your_password = ""

    if letters_exists: symbols += letters
    if digits_exists: symbols += digits
    if specials_exists: symbols += specials

    for _ in range(size):
        sym = randint(0, len(symbols) - 1)
        your_password += symbols[sym]

    return your_password

if __name__ == '__main__':

    password_size = int(input('Введите длину вашего пароля: '))

    letters_include = int(input('Включить в пароль буквы? [ 1 (да) / 0 (нет) ]: '))
    digits_include = int(input('Включить в пароль цифры? [ 1 (да) / 0 (нет) ]: '))
    specials_include = int(input('Включить в пароль спец. символы? [ 1 (да) / 0 (нет) ]: '))

    password = generate_password(password_size, letters_include, digits_include, specials_include)

    are_saved = int(input(f'Ваш пароль: {password}. Хотите его сохранить? [ 1 (да) / 0 (нет) ]'))
    if are_saved:
        with open('saved_passwords', 'a', encoding='utf-8') as file_passwords:
            today_date = datetime.today()
            file_passwords.write(f'[{today_date}]: {password}\n')
            print('Ваш пароль сохранён!')