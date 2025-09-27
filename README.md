# SQL Learning Project

Учебный проект для изучения SQL с использованием SQLite. Проект включает примеры работы с базой данных, различные типы запросов и демонстрацию лучших практик.

## Структура проекта

- `generate_products.py` - скрипт для генерации тестовых товаров
- `generate_orders.py` - скрипт для генерации случайных заказов
- `sql_select_examples.md` - примеры SELECT запросов
- `sql_joins_tutorial.md` - руководство по JOIN операциям
- `sql_security_example.md` - примеры безопасной работы с SQL

## Структура базы данных

### Таблица Products
```sql
CREATE TABLE Products (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    article VARCHAR(10) NOT NULL,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    description TEXT,
    price DECIMAL(10,2) NOT NULL
);
```

### Таблица Orders
```sql
CREATE TABLE Orders (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Product_ID INTEGER,
    Quantity INTEGER,
    Order_Date DATE,
    FOREIGN KEY (Product_ID) REFERENCES Products(ID)
);
```

## Как использовать

1. Клонировать репозиторий:
```bash
git clone [URL репозитория]
```

2. Создать тестовые данные:
```bash
python generate_products.py  # Генерация товаров
python generate_orders.py    # Генерация заказов
```

3. Изучить примеры в markdown файлах:
- `sql_select_examples.md` - примеры SELECT запросов
- `sql_joins_tutorial.md` - руководство по JOIN
- `sql_security_example.md` - примеры безопасной работы

## Учебные материалы

1. **SELECT запросы**
   - Базовые запросы
   - Фильтрация и сортировка
   - Агрегация данных
   - Подзапросы

2. **JOIN операции**
   - INNER JOIN
   - LEFT JOIN
   - Примеры сложных JOIN

3. **Безопасность**
   - Примеры SQL-инъекций
   - Правильное использование параметров
   - Лучшие практики

## Лицензия

MIT 