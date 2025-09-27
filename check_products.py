import sqlite3

def execute_sql_file(db_path: str, sql_file: str):
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        with open(sql_file, 'r', encoding='utf-8') as file:
            sql_script = file.read()
            cursor.executescript(sql_script)
        conn.commit()

def show_products(db_path: str):
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM products WHERE category = 'Продукты питания'")
        print("\nСписок продуктов питания в базе:")
        print("-" * 80)
        for row in cursor.fetchall():
            print(f"ID: {row[0]}")
            print(f"Артикул: {row[1]}")
            print(f"Название: {row[2]}")
            print(f"Категория: {row[3]}")
            print(f"Описание: {row[4]}")
            print(f"Цена: {row[5]} руб.")
            print("-" * 80)

if __name__ == '__main__':
    # Выполняем SQL-запросы
    execute_sql_file('learning.db', 'insert_icecream.sql')
    # Показываем результат
    show_products('learning.db') 