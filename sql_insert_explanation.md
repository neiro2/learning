# Вставка случайных записей в таблицу товаров (SQL INSERT)

В этом руководстве мы разберем SQL-запрос для создания таблицы товаров и заполнения её 1000 случайными записями.

## 1. Создание таблицы

Сначала создадим таблицу для хранения информации о товарах:

```sql
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    article VARCHAR(10) NOT NULL,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    description TEXT,
    price DECIMAL(10,2) NOT NULL
);
```

### Пояснение структуры таблицы:
- `id` - уникальный идентификатор товара (автоинкрементируется)
- `article` - артикул товара (строка до 10 символов)
- `name` - название товара (строка до 100 символов)
- `category` - категория товара (строка до 50 символов)
- `description` - описание товара (текстовое поле)
- `price` - цена товара (десятичное число с 2 знаками после запятой)

## 2. Вставка случайных данных

```sql
WITH RECURSIVE numbers AS (
    SELECT 1 as n
    UNION ALL
    SELECT n + 1 FROM numbers WHERE n < 1000
)
INSERT INTO products (article, name, category, description, price)
SELECT 
    'ART-' || printf('%04d', ABS(RANDOM() % 10000)) as article,
    CASE (ABS(RANDOM()) % 5)
        WHEN 0 THEN 'Смартфон'
        WHEN 1 THEN 'Ноутбук'
        WHEN 2 THEN 'Планшет'
        WHEN 3 THEN 'Монитор'
        ELSE 'Клавиатура'
    END || ' ' || CAST(ABS(RANDOM() % 1000) as TEXT) as name,
    CASE (ABS(RANDOM()) % 4)
        WHEN 0 THEN 'Электроника'
        WHEN 1 THEN 'Компьютеры'
        WHEN 2 THEN 'Аксессуары'
        ELSE 'Гаджеты'
    END as category,
    'Описание товара ' || CAST(ABS(RANDOM() % 1000) as TEXT) || 
    '. Качественный продукт с отличными характеристиками.' as description,
    ROUND(CAST((ABS(RANDOM()) % 100000 + 1000) as FLOAT) / 100, 2) as price
FROM numbers;
```

### Разбор запроса по частям:

1. **Рекурсивный CTE (WITH RECURSIVE)**:
   ```sql
   WITH RECURSIVE numbers AS (
       SELECT 1 as n
       UNION ALL
       SELECT n + 1 FROM numbers WHERE n < 1000
   )
   ```
   - Создает временную последовательность чисел от 1 до 1000
   - Используется как основа для генерации 1000 записей

2. **Генерация артикула**:
   ```sql
   'ART-' || printf('%04d', ABS(RANDOM() % 10000)) as article
   ```
   - Создает артикул в формате "ART-XXXX"
   - `printf('%04d', ...)` форматирует число до 4 знаков с ведущими нулями
   - `ABS(RANDOM() % 10000)` генерирует случайное число от 0 до 9999

3. **Генерация названия**:
   ```sql
   CASE (ABS(RANDOM()) % 5)
       WHEN 0 THEN 'Смартфон'
       WHEN 1 THEN 'Ноутбук'
       ...
   END || ' ' || CAST(ABS(RANDOM() % 1000) as TEXT) as name
   ```
   - Выбирает случайное название из списка
   - Добавляет к названию случайный номер

4. **Генерация цены**:
   ```sql
   ROUND(CAST((ABS(RANDOM()) % 100000 + 1000) as FLOAT) / 100, 2) as price
   ```
   - Генерирует случайную цену от 10.00 до 1000.00
   - `ROUND(..., 2)` округляет до 2 знаков после запятой

## Как использовать запрос

1. Сначала выполните создание таблицы (первый запрос)
2. Затем выполните вставку данных (второй запрос)
3. Для проверки результата можно использовать:
   ```sql
   SELECT * FROM products LIMIT 5;
   ```

## Примечания

- Запрос использует функцию `RANDOM()` для генерации случайных значений
- Все строковые значения имеют ограничения по длине согласно структуре таблицы
- Цены генерируются в диапазоне от 10.00 до 1000.00 с двумя десятичными знаками
- Каждая запись получает уникальный автоинкрементный ID 