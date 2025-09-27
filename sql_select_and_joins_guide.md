# Руководство по использованию SELECT и JOIN в SQL

## Содержание
1. [Базовый синтаксис SELECT](#базовый-синтаксис-select)
2. [Создание связанных таблиц](#создание-связанных-таблиц)
3. [Операторы и функции в SELECT](#операторы-и-функции-в-select)
4. [Типы JOIN операций](#типы-join-операций)
5. [Практические примеры](#практические-примеры)

## Базовый синтаксис SELECT

```sql
SELECT [DISTINCT] column1, column2, ...
FROM table_name
[WHERE condition]
[GROUP BY column1, column2, ...]
[HAVING condition]
[ORDER BY column1 [ASC|DESC]]
[LIMIT number];
```

### Простые примеры SELECT

```sql
-- Выбор всех столбцов
SELECT * FROM products;

-- Выбор конкретных столбцов
SELECT name, price FROM products;

-- Выбор уникальных значений
SELECT DISTINCT category FROM products;

-- Сортировка результатов
SELECT name, price 
FROM products 
ORDER BY price DESC;

-- Ограничение количества результатов
SELECT name, price 
FROM products 
LIMIT 5;
```

## Создание связанных таблиц

Давайте создадим таблицу поставщиков (suppliers) и свяжем её с таблицей products:

```sql
-- Создание таблицы поставщиков
CREATE TABLE suppliers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL,
    contact_person VARCHAR(100),
    phone VARCHAR(20),
    email VARCHAR(100),
    address TEXT
);

-- Добавление внешнего ключа в таблицу products
ALTER TABLE products
ADD COLUMN supplier_id INTEGER,
ADD FOREIGN KEY (supplier_id) REFERENCES suppliers(id);

-- Пример добавления поставщиков
INSERT INTO suppliers (name, contact_person, phone, email, address) VALUES
('Хладокомбинат №1', 'Иванов Иван', '+7-900-123-45-67', 'ivanov@hlad.ru', 'г. Москва, ул. Морозная, 1'),
('ООО Молочные продукты', 'Петрова Анна', '+7-900-765-43-21', 'petrova@milk.ru', 'г. Санкт-Петербург, пр. Молочный, 10');
```

## Операторы и функции в SELECT

### 1. Операторы сравнения
```sql
-- Больше, меньше, равно
SELECT * FROM products WHERE price > 100;
SELECT * FROM products WHERE price <= 500;
SELECT * FROM products WHERE category = 'Продукты питания';

-- BETWEEN
SELECT * FROM products WHERE price BETWEEN 100 AND 500;

-- IN
SELECT * FROM products WHERE category IN ('Продукты питания', 'Замороженные продукты');

-- LIKE
SELECT * FROM products WHERE name LIKE 'Мороженое%';
SELECT * FROM products WHERE description LIKE '%Premium%';
```

### 2. Логические операторы
```sql
-- AND
SELECT * FROM products 
WHERE category = 'Продукты питания' 
AND price < 100;

-- OR
SELECT * FROM products 
WHERE category = 'Электроника' 
OR price > 1000;

-- NOT
SELECT * FROM products 
WHERE NOT category = 'Электроника';
```

### 3. Агрегатные функции
```sql
-- COUNT
SELECT COUNT(*) FROM products;

-- SUM
SELECT SUM(price) FROM products;

-- AVG
SELECT AVG(price) FROM products;

-- MAX/MIN
SELECT MAX(price), MIN(price) FROM products;

-- GROUP BY с агрегацией
SELECT category, 
       COUNT(*) as products_count,
       AVG(price) as avg_price
FROM products
GROUP BY category;
```

### 4. Строковые функции
```sql
-- UPPER/LOWER
SELECT UPPER(name), LOWER(description) FROM products;

-- SUBSTR
SELECT name, SUBSTR(description, 1, 50) as short_description 
FROM products;

-- LENGTH
SELECT name, LENGTH(description) as desc_length 
FROM products;
```

## Типы JOIN операций

### 1. INNER JOIN
```sql
-- Выбор товаров с информацией о поставщиках
SELECT p.name as product_name, 
       p.price, 
       s.name as supplier_name,
       s.phone
FROM products p
INNER JOIN suppliers s ON p.supplier_id = s.id;
```

### 2. LEFT JOIN
```sql
-- Все товары, даже без поставщиков
SELECT p.name as product_name,
       s.name as supplier_name
FROM products p
LEFT JOIN suppliers s ON p.supplier_id = s.id;
```

### 3. RIGHT JOIN
```sql
-- Все поставщики, даже без товаров
SELECT p.name as product_name,
       s.name as supplier_name
FROM products p
RIGHT JOIN suppliers s ON p.supplier_id = s.id;
```

### 4. FULL JOIN (в SQLite эмулируется через UNION)
```sql
-- Все товары и все поставщики
SELECT p.name as product_name,
       s.name as supplier_name
FROM products p
LEFT JOIN suppliers s ON p.supplier_id = s.id
UNION
SELECT p.name as product_name,
       s.name as supplier_name
FROM products p
RIGHT JOIN suppliers s ON p.supplier_id = s.id;
```

## Практические примеры

### 1. Сложные выборки с группировкой
```sql
-- Анализ товаров по категориям
SELECT 
    category,
    COUNT(*) as total_products,
    ROUND(AVG(price), 2) as avg_price,
    MIN(price) as min_price,
    MAX(price) as max_price,
    SUM(price) as total_value
FROM products
GROUP BY category
HAVING COUNT(*) > 1
ORDER BY total_value DESC;
```

### 2. Подзапросы
```sql
-- Товары с ценой выше средней
SELECT name, price
FROM products
WHERE price > (
    SELECT AVG(price) FROM products
);

-- Товары из категорий с более чем 5 товарами
SELECT *
FROM products
WHERE category IN (
    SELECT category 
    FROM products 
    GROUP BY category 
    HAVING COUNT(*) > 5
);
```

### 3. Сложные JOIN запросы
```sql
-- Анализ поставщиков и их товаров
SELECT 
    s.name as supplier_name,
    COUNT(p.id) as products_count,
    ROUND(AVG(p.price), 2) as avg_product_price,
    GROUP_CONCAT(p.name) as product_list
FROM suppliers s
LEFT JOIN products p ON s.id = p.supplier_id
GROUP BY s.id
ORDER BY products_count DESC;
```

### 4. Использование WITH (CTE - Common Table Expression)
```sql
-- Анализ цен с использованием CTE
WITH price_categories AS (
    SELECT 
        CASE 
            WHEN price < 100 THEN 'Низкая'
            WHEN price < 500 THEN 'Средняя'
            ELSE 'Высокая'
        END as price_category,
        id,
        name,
        price
    FROM products
)
SELECT 
    price_category,
    COUNT(*) as products_count,
    ROUND(AVG(price), 2) as avg_price
FROM price_categories
GROUP BY price_category;
```

## Лучшие практики

1. **Избегайте SELECT * в продакшене**
   - Указывайте конкретные столбцы
   - Это улучшает производительность
   - Делает код более поддерживаемым

2. **Используйте алиасы для таблиц**
   ```sql
   SELECT p.name, p.price, s.name as supplier_name
   FROM products p
   JOIN suppliers s ON p.supplier_id = s.id;
   ```

3. **Оптимизируйте JOIN операции**
   - Используйте индексы для JOIN-полей
   - Избегайте множественных JOIN там, где можно обойтись подзапросом

4. **Используйте EXPLAIN для анализа запросов**
   ```sql
   EXPLAIN QUERY PLAN
   SELECT * FROM products p
   JOIN suppliers s ON p.supplier_id = s.id;
   ```

## Частые ошибки

1. ❌ Неправильное использование агрегатных функций
   ```sql
   -- Неправильно
   SELECT category, name, COUNT(*) FROM products;
   
   -- Правильно
   SELECT category, COUNT(*) 
   FROM products 
   GROUP BY category;
   ```

2. ❌ Забытые условия в JOIN
   ```sql
   -- Можем получить декартово произведение
   SELECT * FROM products, suppliers;
   
   -- Правильно
   SELECT * FROM products p
   JOIN suppliers s ON p.supplier_id = s.id;
   ```

3. ❌ Неэффективные подзапросы
   ```sql
   -- Неэффективно
   SELECT * FROM products
   WHERE category IN (SELECT DISTINCT category FROM products);
   
   -- Лучше
   SELECT DISTINCT * FROM products;
   ```

## Полезные советы

1. Всегда начинайте с простых запросов и постепенно усложняйте их
2. Используйте комментарии для сложных запросов
3. Тестируйте запросы на небольших наборах данных
4. Используйте транзакции для сложных операций
5. Создавайте индексы для часто используемых в JOIN и WHERE полей 