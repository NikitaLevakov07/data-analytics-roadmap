# Исключения и обработка ошибок

[← Файлы и исключения](../README.md)

## Изученные темы

- Иерархия исключений Python и чтение traceback.
- try, except, else, finally.
- Перехват конкретных исключений, несколько except, as.
- raise, повторное возбуждение исключения.
- Собственные классы исключений и проверка входных данных.

## Практика

- [Практика](practice.py)

Статус: изучено, выполнены пять практических задач.

---

## Теория

### 1. Ошибки и исключения

Исключение — объект класса, сигнализирующий о нештатной ситуации. Ошибки бывают синтаксическими, возникающими при выполнении и логическими. Логическая ошибка может не вызывать исключения. SyntaxError также является классом исключения, хотя обычно возникает при разборе кода.

При делении 10 / 0 возникает ZeroDivisionError. Если исключение не обработано, выполнение текущей программы обычно завершается с traceback.

### 2. Иерархия

```text
BaseException
├── SystemExit
├── KeyboardInterrupt
├── GeneratorExit
└── Exception
    ├── ArithmeticError
    │   └── ZeroDivisionError
    ├── LookupError
    │   ├── IndexError
    │   └── KeyError
    ├── OSError
    │   ├── FileNotFoundError
    │   └── PermissionError
    ├── ValueError
    ├── TypeError
    └── ...
```

Это упрощённая схема. Exception — базовый класс большинства обычных исключений. BaseException — общий предок всех исключений. KeyboardInterrupt связан с прерыванием пользователем, SystemExit — с запросом завершения, GeneratorExit — с закрытием генератора.

| Класс | Причина |
|---|---|
| ZeroDivisionError | Деление на ноль |
| ValueError | Недопустимое значение, например int("abc") |
| TypeError | Неподходящий тип, например 1 + "a" |
| IndexError | Индекс вне границ |
| KeyError | Отсутствующий ключ словаря |
| FileNotFoundError | Файл не найден |
| PermissionError | Недостаточно прав |
| AttributeError | Отсутствующий атрибут |
| NameError | Неопределённое имя |
| MemoryError | Не удалось выделить память |
| ImportError | Ошибка импорта |
| ModuleNotFoundError | Модуль не найден |

### 3. try и except

```python
try:
    number = int(input())
    result = 100 / number
except ValueError:
    print("Введите число")
except ZeroDivisionError:
    print("Число не должно быть нулём")

print("Продолжаем")
```

При исключении оставшаяся часть try пропускается. Выполняется первый подходящий обработчик, учитывающий наследование. Если обработчик завершился нормально, выполнение продолжается после конструкции. Необработанное исключение распространяется дальше.

Несколько типов можно объединить: `except (ValueError, ZeroDivisionError):`.

### 4. Объект исключения

```python
try:
    number = int("hello")
except ValueError as e:
    print(e)
    print(type(e))
```

e — экземпляр исключения. print(e) выводит сообщение, а type(e) — класс. Имя переменной произвольное.

### 5. Выбор обработчика

except ValueError перехватывает ValueError и подклассы. except Exception перехватывает большинство обычных исключений. Пустой except перехватывает все исключения, включая KeyboardInterrupt и SystemExit. Предпочтительны конкретные обработчики: широкие могут скрыть ошибки. Располагать обработчики нужно от частных к общим.

### 6. else и finally

```python
try:
    number = int("100")
except ValueError:
    print("Некорректное число")
else:
    print(number)
finally:
    print("Завершение")
```

else выполняется при нормальном завершении try без исключения и без досрочного выхода через return, break или continue. Исключения из else не перехватываются предшествующими except.

finally выполняется при нормальном завершении, обработанном или необработанном исключении, а также при выходе через return. Принудительное завершение процесса может помешать его выполнению. Не следует использовать return в finally, поскольку он может подавить исключение или заменить возвращаемое значение.

```python
file = open("sales.txt", "r", encoding="utf-8")
try:
    sales = [int(line) for line in file]
except ValueError:
    print("Некорректные данные")
finally:
    file.close()
```

Здесь open находится вне try, поэтому ошибка открытия не обрабатывается этой конструкцией.

### 7. raise

```python
def calculate_conversion(visitors, buyers):
    if visitors <= 0:
        raise ValueError("Количество посетителей должно быть положительным")
    if not 0 <= buyers <= visitors:
        raise ValueError("Некорректное количество покупателей")
    return buyers / visitors

try:
    print(calculate_conversion(100, 150))
except ValueError as e:
    print(e)
```

raise создаёт ситуацию распространения исключения; его можно перехватить обычным обработчиком. В примере создаётся экземпляр ValueError с сообщением.

Простой raise повторно выбрасывает активное исключение:

```python
try:
    number = int("hello")
except ValueError as e:
    print(e)
    raise
```

Без активного исключения простой raise вызывает RuntimeError.

### 8. Пользовательские исключения

```python
class InvalidConversionError(ValueError):
    pass

def validate_conversion(conversion):
    if not 0 <= conversion <= 1:
        raise InvalidConversionError("Конверсия должна быть от 0 до 1")
    return conversion

try:
    validate_conversion(1.5)
except InvalidConversionError as e:
    print(e)
```

Собственные исключения наследуют от Exception или подходящего подкласса. Они позволяют различать специфические проблемы приложения. Если встроенного типа достаточно, создавать новый необязательно.

### 9. Распространение и traceback

```python
def read_data():
    return int("hello")

def calculate_metrics():
    return read_data()

def generate_report():
    return calculate_metrics()

try:
    generate_report()
except ValueError as e:
    print(f"Ошибка отчёта: {e}")
```

Исключение распространяется вверх по стеку вызовов до подходящего обработчика. При раскрутке стека выполняются соответствующие finally. Traceback показывает цепочку вызовов, файлы и номера строк, тип исключения и сообщение. При необработанном исключении Python обычно выводит traceback автоматически.

### 10. Практические рекомендации

- Проверять входные данные и бизнес-ограничения.
- Перехватывать ожидаемые исключения конкретных типов.
- Ограничивать try потенциально проблемными операциями.
- Не скрывать неожиданные ошибки.
- Освобождать ресурсы в finally; контекстные менеджеры изучаются отдельно.
- Не подменять отсутствующие или некорректные данные нулём без обоснования.
