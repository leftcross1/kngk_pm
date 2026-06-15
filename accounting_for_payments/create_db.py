import sqlite3
def create_database():
    conn = sqlite3.connect('bank.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            currency TEXT NOT NULL,
            amount REAL NOT NULL,
            fee REAL NOT NULL
        )
    ''')
    conn.commit()
    conn.close()
    print("База данных 'bank.db' и таблица 'transactions' созданы.")
if __name__ == "__main__":
    create_database()
