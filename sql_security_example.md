# SQL Инъекции и Безопасность

## Пример небезопасного кода

```python
# ❌ Небезопасный код с конкатенацией строк
def find_product_unsafe(product_name):
    cursor.execute(f"SELECT * FROM Products WHERE name = '{product_name}'")
    return cursor.fetchall()

# Пример вызова, который может быть опасным:
# find_product_unsafe("мороженое' OR '1'='1")
# Это приведет к выполнению:
# SELECT * FROM Products WHERE name = 'мороженое' OR '1'='1'
# И вернет ВСЕ записи из таблицы!
```

## Правильный (безопасный) код

```python
# ✅ Безопасный код с параметризацией
def find_product_safe(product_name):
    cursor.execute("SELECT * FROM Products WHERE name = ?", (product_name,))
    return cursor.fetchall()

# Пример безопасного вызова:
# find_product_safe("мороженое' OR '1'='1")
# Будет искать точное совпадение, включая кавычки
```

## Риски небезопасного кода

1. **SQL-инъекция** - злоумышленник может:
   - Получить доступ ко всем данным
   - Изменить или удалить данные
   - Выполнить произвольный SQL-код

2. **Примеры опасных инъекций:**
```sql
-- Получение всех данных
product_name = "' OR '1'='1"

-- Удаление данных
product_name = "'; DELETE FROM Products; --"

-- Изменение данных
product_name = "'; UPDATE Products SET price = 0; --"
```

## Правила безопасности

1. **ВСЕГДА используйте параметризованные запросы**
   ```python
   # Для одного параметра
   cursor.execute("SELECT * FROM Products WHERE name = ?", (name,))
   
   # Для нескольких параметров
   cursor.execute("SELECT * FROM Products WHERE category = ? AND price > ?", 
                 (category, min_price))
   ```

2. **Никогда не используйте:**
   - Конкатенацию строк (f-строки, +, format())
   - Прямую подстановку значений в SQL
   
3. **Дополнительные меры:**
   - Проверяйте типы входных данных
   - Ограничивайте права доступа к базе данных
   - Используйте prepared statements
   ```python
   # Пример prepared statement в sqlite3
   cursor.execute("PREPARE find_product FROM 'SELECT * FROM Products WHERE name = ?'")
   cursor.execute("EXECUTE find_product (?)", (product_name,))
   ``` 