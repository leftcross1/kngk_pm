import sqlite3

def show_all_transactions():
    conn = sqlite3.connect('bank.db')
    cursor = conn.cursor()
    cursor.execute("SELECT rowid, currency, amount, fee FROM transactions")
    rows = cursor.fetchall()
    conn.close()
    
    if not rows:
        print("Таблица transactions пуста.")
        return
    
    print("\n--- Список транзакций ---")
    print(f"{'№':<5} {'Валюта':<8} {'Сумма':<12} {'Комиссия':<12}")
    print("-" * 40)
    for row in rows:
        print(f"{row[0]:<5} {row[1]:<8} {row[2]:<12.2f} {row[3]:<12.2f}")

if __name__ == "__main__":
    show_all_transactions()