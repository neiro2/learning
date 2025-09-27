# Учебное пособие по SQL JOIN операциям

## Введение в JOIN операции

JOIN операции в SQL позволяют нам объединять данные из разных таблиц. В нашем примере мы работаем с двумя таблицами:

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

## Типы JOIN операций

### 1. INNER JOIN
📝 **Определение**: Возвращает только те записи, где есть совпадения в обеих таблицах.

```sql
-- Базовый пример INNER JOIN
SELECT 
    p.name as product_name,
    p.price,
    o.Quantity,
    o.Order_Date
FROM Products p
INNER JOIN Orders o ON p.ID = o.Product_ID;
```
![INNER JOIN](https://i.imgur.com/VLLYp.png)

### 2. LEFT JOIN (LEFT OUTER JOIN)
📝 **Определение**: Возвращает все записи из левой таблицы и совпадающие из правой.

```sql
-- Пример LEFT JOIN: все товары и их заказы (если есть)
SELECT 
    p.name as product_name,
    p.price,
    COALESCE(o.Quantity, 0) as ordered_quantity,
    o.Order_Date
FROM Products p
LEFT JOIN Orders o ON p.ID = o.Product_ID;
```

### 3. Практические примеры

#### Пример 1: Анализ продаж
```sql
-- Подсчет количества заказов для каждого товара
SELECT 
    p.name as product_name,
    COUNT(o.ID) as orders_count,
    SUM(o.Quantity) as total_quantity,
    ROUND(SUM(o.Quantity * p.price), 2) as total_revenue
FROM Products p
LEFT JOIN Orders o ON p.ID = o.Product_ID
GROUP BY p.ID, p.name
ORDER BY total_revenue DESC;
```

#### Пример 2: Товары без заказов
```sql
-- Найти товары, которые никто не заказывал
SELECT 
    p.name as product_name,
    p.price,
    p.category
FROM Products p
LEFT JOIN Orders o ON p.ID = o.Product_ID
WHERE o.ID IS NULL;
```

#### Пример 3: Статистика по датам
```sql
-- Анализ продаж по дням
SELECT 
    o.Order_Date,
    COUNT(DISTINCT p.ID) as unique_products,
    SUM(o.Quantity) as total_items,
    ROUND(SUM(o.Quantity * p.price), 2) as daily_revenue
FROM Orders o
INNER JOIN Products p ON o.Product_ID = p.ID
GROUP BY o.Order_Date
ORDER BY o.Order_Date DESC;
```

## Упражнения для практики

### Упражнение 1: Базовый JOIN
🎯 **Задача**: Получить список всех заказов с информацией о товаре

```sql
-- Ваше решение:
SELECT 
    o.ID as order_id,
    p.name as product_name,
    o.Quantity,
    o.Order_Date
FROM Orders o
JOIN Products p ON o.Product_ID = p.ID;
```

### Упражнение 2: Агрегация с JOIN
🎯 **Задача**: Посчитать общую сумму продаж по категориям товаров

```sql
-- Ваше решение:
SELECT 
    p.category,
    COUNT(o.ID) as orders_count,
    SUM(o.Quantity) as total_quantity,
    ROUND(SUM(o.Quantity * p.price), 2) as total_sales
FROM Products p
LEFT JOIN Orders o ON p.ID = o.Product_ID
GROUP BY p.category
ORDER BY total_sales DESC;
```

### Упражнение 3: Сложный анализ
🎯 **Задача**: Найти топ-3 самых продаваемых товара в каждой категории

```sql
WITH ProductSales AS (
    SELECT 
        p.ID,
        p.name,
        p.category,
        SUM(o.Quantity) as total_sold,
        ROW_NUMBER() OVER (PARTITION BY p.category ORDER BY SUM(o.Quantity) DESC) as rank
    FROM Products p
    LEFT JOIN Orders o ON p.ID = o.Product_ID
    GROUP BY p.ID, p.name, p.category
)
SELECT 
    category,
    name as product_name,
    total_sold
FROM ProductSales
WHERE rank <= 3
ORDER BY category, rank;
```

## Лучшие практики при работе с JOIN

1. **Используйте алиасы таблиц**
   ```sql
   -- Хорошо
   SELECT p.name, o.Quantity 
   FROM Products p 
   JOIN Orders o ON p.ID = o.Product_ID;
   
   -- Плохо
   SELECT Products.name, Orders.Quantity 
   FROM Products 
   JOIN Orders ON Products.ID = Orders.Product_ID;
   ```

2. **Правильно выбирайте тип JOIN**
   - INNER JOIN - когда нужны только совпадающие записи
   - LEFT JOIN - когда нужны все записи из первой таблицы
   - RIGHT JOIN - когда нужны все записи из второй таблицы (в SQLite лучше использовать LEFT JOIN)

3. **Оптимизация производительности**
   - Создавайте индексы для JOIN-полей
   ```sql
   CREATE INDEX idx_product_id ON Orders(Product_ID);
   ```
   - Избегайте JOIN с подзапросами где возможно

## Частые ошибки

❌ **Ошибка 1**: Отсутствие условия JOIN
```sql
-- Неправильно (декартово произведение)
SELECT * FROM Products, Orders;

-- Правильно
SELECT * FROM Products p JOIN Orders o ON p.ID = o.Product_ID;
```

❌ **Ошибка 2**: Неправильная группировка
```sql
-- Неправильно
SELECT p.name, p.category, COUNT(o.ID)
FROM Products p JOIN Orders o ON p.ID = o.Product_ID;

-- Правильно
SELECT p.name, p.category, COUNT(o.ID)
FROM Products p 
JOIN Orders o ON p.ID = o.Product_ID
GROUP BY p.name, p.category;
```

## Проверка понимания

📝 **Задание 1**: Напишите запрос, который покажет:
- Название товара
- Количество заказов
- Среднее количество в одном заказе
- Общую сумму продаж

📝 **Задание 2**: Найдите товары, которые:
- Заказывали более 3 раз
- На сумму более 1000 рублей
- Отсортируйте по популярности

## Дополнительные материалы

1. **Визуализация типов JOIN**:
   - INNER JOIN: ⭕ (пересечение кругов)
   - LEFT JOIN: 🌓 (левый круг полностью)
   - RIGHT JOIN: 🌗 (правый круг полностью)
   - FULL JOIN: ⭕️➕⭕️ (оба круга полностью)

2. **Советы по отладке**:
   - Начинайте с простых JOIN
   - Добавляйте условия постепенно
   - Проверяйте количество строк до и после JOIN
   - Используйте EXPLAIN QUERY PLAN для анализа производительности 