# Руководство по использованию оператора UPDATE в SQL

Оператор UPDATE используется для изменения существующих записей в таблице. В этом руководстве мы рассмотрим различные способы использования UPDATE на примере нашей таблицы Products.

## Базовый синтаксис

```sql
UPDATE table_name
SET column1 = value1, column2 = value2, ...
WHERE condition;
```

### Важные части запроса:
- `UPDATE table_name` - указывает таблицу для обновления
- `SET column = value` - определяет, какие столбцы и на какие значения нужно изменить
- `WHERE condition` - условие, определяющее, какие строки нужно обновить

> ⚠️ **ВАЖНО**: Если не указать WHERE, будут обновлены ВСЕ записи в таблице!

## Примеры использования UPDATE

### 1. Обновление одного поля

```sql
-- Изменение цены для конкретного товара по артикулу
UPDATE products
SET price = 599.99
WHERE article = 'ART-3721';
```

### 2. Обновление нескольких полей

```sql
-- Изменение названия и описания товара
UPDATE products
SET 
    name = 'Мороженое Premium',
    description = 'Премиальное мороженое высшего качества',
    price = 699.99
WHERE article = 'ART-3721';
```

### 3. Обновление с использованием математических операций

```sql
-- Увеличение цены на 10%
UPDATE products
SET price = price * 1.10
WHERE category = 'Продукты питания';

-- Уменьшение цены на 50 рублей
UPDATE products
SET price = price - 50
WHERE price > 500;
```

### 4. Обновление с использованием CASE

```sql
-- Изменение цены в зависимости от текущей стоимости
UPDATE products
SET price = 
    CASE 
        WHEN price < 100 THEN price * 1.15  -- +15% для дешевых товаров
        WHEN price < 500 THEN price * 1.10  -- +10% для средних
        ELSE price * 1.05                   -- +5% для дорогих
    END
WHERE category = 'Продукты питания';
```

### 5. Обновление с подзапросом

```sql
-- Установка средней цены категории для товаров без цены
UPDATE products
SET price = (
    SELECT AVG(price)
    FROM products p2
    WHERE p2.category = products.category
)
WHERE price IS NULL;
```

## Практические примеры для нашей базы

### Обновление информации о мороженом

```sql
-- Добавление информации о производителе
UPDATE products
SET description = description || ' Производитель: Хладокомбинат №1'
WHERE name LIKE 'Мороженое%';

-- Изменение категории на более специфичную
UPDATE products
SET category = 'Замороженные продукты'
WHERE category = 'Продукты питания' 
AND name LIKE 'Мороженое%';
```

### Массовое обновление цен

```sql
-- Сезонная скидка 20% на все мороженое
UPDATE products
SET 
    price = ROUND(price * 0.8, 2),
    description = description || ' (Сезонная скидка 20%)'
WHERE name LIKE 'Мороженое%';
```

## Лучшие практики

1. **Всегда используйте WHERE**
   - Сначала проверьте выборку через SELECT
   - Убедитесь, что WHERE выбирает нужные записи

2. **Используйте транзакции для безопасности**
   ```sql
   BEGIN TRANSACTION;
   UPDATE products SET ...;
   -- Проверьте результат
   COMMIT; -- или ROLLBACK при ошибке
   ```

3. **Делайте резервную копию перед массовыми обновлениями**

4. **Проверяйте результат**
   ```sql
   -- До обновления
   SELECT * FROM products WHERE article = 'ART-3721';
   -- Обновление
   UPDATE products SET price = 599.99 WHERE article = 'ART-3721';
   -- После обновления
   SELECT * FROM products WHERE article = 'ART-3721';
   ```

## Частые ошибки

1. ❌ Забыли указать WHERE
   ```sql
   UPDATE products SET price = 599.99; -- Обновит ВСЕ записи!
   ```

2. ❌ Неправильное условие в WHERE
   ```sql
   UPDATE products SET price = 599.99 WHERE article = 'Art-3721'; -- Регистр имеет значение!
   ```

3. ❌ Неправильный формат данных
   ```sql
   UPDATE products SET price = 'дорого'; -- Ошибка типа данных
   ```

## Полезные советы

1. Используйте комментарии для документирования изменений
2. Проверяйте количество затронутых строк после UPDATE
3. Делайте сложные обновления пошагово
4. Используйте временные таблицы для сложных обновлений

## Дополнительные примеры

### Условное обновление с проверкой существующих значений

```sql
-- Обновление цены только если новая цена выше старой
UPDATE products
SET price = 599.99
WHERE article = 'ART-3721'
AND price < 599.99;
```

### Обновление с использованием данных из других таблиц

```sql
-- Пример с виртуальной таблицей цен
WITH price_updates AS (
    SELECT article, 
           CASE 
               WHEN price < 100 THEN price * 1.2
               WHEN price < 500 THEN price * 1.1
               ELSE price * 1.05
           END as new_price
    FROM products
)
UPDATE products
SET price = price_updates.new_price
FROM price_updates
WHERE products.article = price_updates.article;
``` 