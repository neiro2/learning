# Практические примеры использования SELECT

## 1. SELECT с WHERE + ORDER BY + LIMIT

### Пример 1: Топ-5 самых дорогих товаров
```sql
SELECT 
    article,
    name,
    price,
    category
FROM Products
WHERE price > 0  -- исключаем товары с нулевой ценой
ORDER BY price DESC  -- сортировка по убыванию цены
LIMIT 5;  -- только первые 5 записей
```

### Пример 2: Топ-3 товара в каждой категории
```sql
WITH RankedProducts AS (
    SELECT 
        article,
        name,
        category,
        price,
        ROW_NUMBER() OVER (PARTITION BY category ORDER BY price DESC) as rank
    FROM Products
)
SELECT 
    article,
    name,
    category,
    price
FROM RankedProducts
WHERE rank <= 3
ORDER BY category, price DESC;
```

### Пример 3: Товары с ценой выше средней в своей категории
```sql
SELECT 
    p.article,
    p.name,
    p.category,
    p.price,
    ROUND(avg_price.category_avg, 2) as avg_category_price
FROM Products p
JOIN (
    SELECT 
        category,
        AVG(price) as category_avg
    FROM Products
    GROUP BY category
) avg_price ON p.category = avg_price.category
WHERE p.price > avg_price.category_avg
ORDER BY p.category, p.price DESC;
```

## 2. Агрегация с GROUP BY и HAVING

### Пример 1: Статистика заказов по категориям
```sql
SELECT 
    p.category,
    COUNT(DISTINCT p.ID) as unique_products,
    COUNT(o.ID) as total_orders,
    SUM(o.Quantity) as total_items_sold,
    ROUND(AVG(p.price), 2) as avg_price,
    ROUND(SUM(o.Quantity * p.price), 2) as total_revenue
FROM Products p
LEFT JOIN Orders o ON p.ID = o.Product_ID
GROUP BY p.category
HAVING total_orders > 0  -- только категории с заказами
ORDER BY total_revenue DESC;
```

### Пример 2: Анализ продаж по ценовым диапазонам
```sql
SELECT 
    category,
    CASE 
        WHEN price < 100 THEN 'Низкая цена (до 100)'
        WHEN price < 500 THEN 'Средняя цена (100-500)'
        ELSE 'Высокая цена (от 500)'
    END as price_range,
    COUNT(*) as products_count,
    ROUND(AVG(price), 2) as avg_price,
    COUNT(DISTINCT o.ID) as orders_count,
    SUM(o.Quantity) as items_sold
FROM Products p
LEFT JOIN Orders o ON p.ID = o.Product_ID
GROUP BY 
    category,
    CASE 
        WHEN price < 100 THEN 'Низкая цена (до 100)'
        WHEN price < 500 THEN 'Средняя цена (100-500)'
        ELSE 'Высокая цена (от 500)'
    END
HAVING products_count > 0
ORDER BY category, price_range;
```

## 3. Поиск по шаблону с LIKE

### Пример 1: Поиск товаров по артикулу
```sql
SELECT 
    article,
    name,
    category,
    price
FROM Products
WHERE article LIKE 'ART-%'  -- поиск по формату артикула
ORDER BY article;
```

### Пример 2: Поиск мороженого
```sql
SELECT 
    article,
    name,
    description,
    price
FROM Products
WHERE UPPER(name) LIKE '%МОРОЖЕНОЕ%'
   OR UPPER(description) LIKE '%МОРОЖЕНОЕ%'
ORDER BY price DESC;
```

### Пример 3: Комбинированный поиск с условиями
```sql
SELECT 
    article,
    name,
    category,
    price,
    description
FROM Products p
LEFT JOIN Orders o ON p.ID = o.Product_ID
WHERE (
    UPPER(name) LIKE '%PREMIUM%'
    OR UPPER(description) LIKE '%PREMIUM%'
)
AND price > 100
GROUP BY p.ID
HAVING COUNT(o.ID) > 0  -- только товары с заказами
ORDER BY 
    CASE WHEN UPPER(name) LIKE '%PREMIUM%' THEN 0 ELSE 1 END,  -- сначала совпадения в названии
    price DESC;
```

## 4. Анализ заказов

### Пример 1: Статистика заказов по дням
```sql
SELECT 
    Order_Date,
    COUNT(DISTINCT Product_ID) as unique_products,
    COUNT(*) as orders_count,
    SUM(Quantity) as total_items,
    ROUND(SUM(Quantity * p.price), 2) as daily_revenue
FROM Orders o
JOIN Products p ON o.Product_ID = p.ID
GROUP BY Order_Date
ORDER BY Order_Date DESC;
```

### Пример 2: Популярные товары
```sql
SELECT 
    p.article,
    p.name,
    p.category,
    COUNT(o.ID) as orders_count,
    SUM(o.Quantity) as total_quantity,
    ROUND(AVG(o.Quantity), 1) as avg_quantity_per_order,
    ROUND(SUM(o.Quantity * p.price), 2) as total_revenue
FROM Products p
JOIN Orders o ON p.ID = o.Product_ID
GROUP BY p.ID
HAVING orders_count >= 3  -- только товары с 3 и более заказами
ORDER BY total_quantity DESC;
```

### Пример 3: Анализ продаж по месяцам
```sql
SELECT 
    strftime('%Y-%m', Order_Date) as month,
    p.category,
    COUNT(DISTINCT o.ID) as orders_count,
    COUNT(DISTINCT p.ID) as unique_products,
    SUM(o.Quantity) as total_quantity,
    ROUND(SUM(o.Quantity * p.price), 2) as total_revenue,
    ROUND(AVG(o.Quantity * p.price), 2) as avg_order_value
FROM Orders o
JOIN Products p ON o.Product_ID = p.ID
GROUP BY 
    strftime('%Y-%m', Order_Date),
    p.category
ORDER BY 
    month DESC,
    total_revenue DESC;
```

## Полезные заметки

1. **Оптимизация запросов:**
   - Создайте индекс для Product_ID в таблице Orders:
     ```sql
     CREATE INDEX idx_product_id ON Orders(Product_ID);
     ```
   - Создайте индекс для часто используемых полей поиска:
     ```sql
     CREATE INDEX idx_product_name ON Products(name);
     CREATE INDEX idx_product_category ON Products(category);
     ```

2. **Форматирование дат:**
   - Используйте strftime для форматирования дат:
     ```sql
     strftime('%Y-%m-%d', Order_Date) as formatted_date,  -- 2024-03-01
     strftime('%d.%m.%Y', Order_Date) as russian_date,    -- 01.03.2024
     strftime('%Y-%m', Order_Date) as month_only          -- 2024-03
     ```

3. **Обработка NULL значений:**
   ```sql
   COALESCE(SUM(o.Quantity), 0) as total_quantity,  -- 0 вместо NULL
   COALESCE(o.Quantity, 0) * p.price as item_total  -- безопасное умножение
   ```

4. **Округление и форматирование:**
   ```sql
   ROUND(price, 2) as price,                    -- округление до копеек
   ROUND(AVG(price), 2) as average_price,       -- среднее с округлением
   PRINTF('%.2f₽', price) as formatted_price    -- форматированная цена
   ``` 