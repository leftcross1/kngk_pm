import sqlite3
def save_transaction_to_db(currency, amount, fee):
    conn = sqlite3.connect('bank.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO transactions (currency, amount, fee)
        VALUES (?, ?, ?)
    ''', (currency, amount, fee))
    conn.commit()
    conn.close()
    print("Транзакция сохранена в базу данных.")
def menu_list():
    while True:
        choice = input("""
                                МЕНЮ
                    -------------------------------------
                       Выберите тип операции: 
                       1. Перевод по СБП
                       2. Перевод по номеру карты (внутри банка)
                       3. Перевод по номеру карты в другой банк
                       4. Перевод по реквизитам
                       0. Выход
                       Ваш выбор: """)
        if choice == '0':
            print("Выход из программы.")
            break
        if choice == '1':
            try:
                total = float(input("Введите сумму перевода: "))
                commission = 0.0
                currency = "RUB"
                save_transaction_to_db(currency, total, commission)
                print(f"Перевод {total} {currency} по СБП выполнен.")
            except ValueError:
                print("Ошибка: введите корректное число.")
        elif choice == '2':
            try:
                total = float(input("Введите сумму перевода: "))
                commission = 0.0
                currency = "RUB"
                save_transaction_to_db(currency, total, commission)
                print(f"Перевод {total} {currency} по номеру карты внутри банка выполнен.")
            except ValueError:
                print("Ошибка: введите корректное число.")
        elif choice == '3':
            try:
                from_where = input("""Откуда совершен перевод: 
1. Мобильное приложение
2. Отделение банка
Ваш выбор: """)
                total = float(input("Введите сумму перевода: "))
                if from_where == '1':
                    commission = total * 0.01
                else:
                    commission = total * 0.03
                if commission < 50:
                    commission = 50
                elif commission > 10000:
                    commission = 10000
                currency = "RUB"
                print("Комиссия перевода составит:", commission)
                save_transaction_to_db(currency, total, commission)
                print(f"Перевод {total} {currency} в другой банк выполнен.")
            except ValueError:
                print("Ошибка: введите корректную сумму.")
        elif choice == '4':
            try:
                total = float(input("Введите сумму перевода: "))
                commission = total * 0.03
                if commission < 50:
                    commission = 50
                elif commission > 10000:
                    commission = 10000
                currency = "RUB"
                print("Комиссия перевода составит:", commission)
                save_transaction_to_db(currency, total, commission)
                print(f"Перевод {total} {currency} по реквизитам выполнен.")
            except ValueError:
                print("Ошибка: введите корректную сумму.")
        else:
            print("ValueError: Некорректное значение. Выберите от 0 до 4.")
        input("\nНажмите Enter, чтобы продолжить...")
if __name__ == "__main__":
    menu_list()