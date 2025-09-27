import sqlite3
import random
from datetime import datetime, timedelta

def get_product_ids(cursor):
    """Получение списка существующих ID товаров"""
    cursor.execute('SELECT ID FROM Products')
    return [row[0] for row in cursor.fetchall()]

def generate_random_date():
    """Генерация случайной даты за последние 30 дней"""
    end_date = datetime.now()
    start_date = end_date - timedelta(days=30)
    random_days = random.randint(0, 30)
    random_date = start_date + timedelta(days=random_days)
    return random_date.strftime('%Y-%m-%d')

def generate_orders(cursor, product_ids, count=100):
    """Генерация случайных заказов"""
    orders = []
    for _ in range(count):
        product_id = random.choice(product_ids)
        quantity = random.randint(1, 10)  # Случайное количество от 1 до 10
        order_date = generate_random_date()
        orders.append((product_id, quantity, order_date))
    
    cursor.executemany(
        'INSERT INTO Orders (Product_ID, Quantity, Order_Date) VALUES (?, ?, ?)',
        orders
    )

def main():
    with sqlite3.connect('learning.db') as conn:
        cursor = conn.cursor()
        
        # Получаем список существующих ID товаров
        product_ids = get_product_ids(cursor)
        
        if not product_ids:
            print("Ошибка: В таблице Products нет товаров!")
            return
        
        # Генерируем и вставляем заказы
        generate_orders(cursor, product_ids)
        
        # Проверяем результат
        cursor.execute('SELECT COUNT(*) FROM Orders')
        orders_count = cursor.fetchone()[0]
        
        print(f"Успешно добавлено заказов: {orders_count}")
        
        # Показываем пример добавленных заказов
        print("\nПример последних 5 добавленных заказов:")
        cursor.execute('''
            SELECT 
                o.ID,
                p.name,
                o.Quantity,
                o.Order_Date,
                p.price,
                o.Quantity * p.price as total_amount
            FROM Orders o
            JOIN Products p ON o.Product_ID = p.ID
            ORDER BY o.ID DESC
            LIMIT 5
        ''')
        
        for row in cursor.fetchall():
            print(f"Заказ #{row[0]}: {row[1]}, Количество: {row[2]}, "
                  f"Дата: {row[3]}, Сумма: {row[5]:.2f} руб.")

if __name__ == '__main__':
    main() 