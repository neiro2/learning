import sqlite3
import random
from typing import List, Tuple

def create_table(cursor: sqlite3.Cursor) -> None:
    """Создание таблицы products, если она не существует"""
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        article VARCHAR(10) NOT NULL,
        name VARCHAR(100) NOT NULL,
        category VARCHAR(50) NOT NULL,
        description TEXT,
        price DECIMAL(10,2) NOT NULL
    )
    ''')

def generate_article() -> str:
    """Генерация случайного артикула в формате ART-XXXX"""
    return f"ART-{random.randint(0, 9999):04d}"

def generate_name() -> str:
    """Генерация случайного названия товара"""
    products = ['Смартфон', 'Ноутбук', 'Планшет', 'Монитор', 'Клавиатура']
    return f"{random.choice(products)} {random.randint(0, 999)}"

def generate_category() -> str:
    """Генерация случайной категории"""
    categories = ['Электроника', 'Компьютеры', 'Аксессуары', 'Гаджеты']
    return random.choice(categories)

def generate_description() -> str:
    """Генерация описания товара"""
    return f"Описание товара {random.randint(0, 999)}. Качественный продукт с отличными характеристиками."

def generate_price() -> float:
    """Генерация случайной цены от 10.00 до 1000.00"""
    return round(random.uniform(10, 1000), 2)

def generate_product() -> Tuple[str, str, str, str, float]:
    """Генерация одной случайной записи о товаре"""
    return (
        generate_article(),
        generate_name(),
        generate_category(),
        generate_description(),
        generate_price()
    )

def generate_products(count: int) -> List[Tuple[str, str, str, str, float]]:
    """Генерация указанного количества случайных записей о товарах"""
    return [generate_product() for _ in range(count)]

def insert_products(cursor: sqlite3.Cursor, products: List[Tuple[str, str, str, str, float]]) -> None:
    """Вставка записей в базу данных"""
    cursor.executemany(
        '''INSERT INTO products (article, name, category, description, price)
           VALUES (?, ?, ?, ?, ?)''',
        products
    )

def main():
    # Количество записей для генерации
    PRODUCTS_COUNT = 1000
    
    # Подключение к базе данных
    with sqlite3.connect('learning.db') as conn:
        cursor = conn.cursor()
        
        # Создание таблицы
        create_table(cursor)
        
        # Генерация и вставка данных
        products = generate_products(PRODUCTS_COUNT)
        insert_products(cursor, products)
        
        # Проверка результата
        cursor.execute('SELECT COUNT(*) FROM products')
        count = cursor.fetchone()[0]
        print(f"Успешно добавлено {count} товаров в базу данных")
        
        # Показать первые 5 записей
        cursor.execute('SELECT * FROM products LIMIT 5')
        print("\nПример добавленных товаров:")
        for row in cursor.fetchall():
            print(row)

if __name__ == '__main__':
    main() 