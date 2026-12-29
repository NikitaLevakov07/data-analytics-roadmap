# Принципы ООП

Темы: Наследование, полиморфизм, абстракция, super(), переопределение, абстрактные классы, композиция, агрегация и утиная типизация.

- [Практика](practice.py) — выполнено задач: 6.

Статус: Изучено — теория и практика завершены.

---

## Теория

Конспект для быстрого повторения. Инкапсуляция подробно разобрана в [первом топике](../01-classes-and-objects/README.md).

### 1. Наследование

Наследование позволяет расширять существующий класс, повторно использовать его методы и переопределять поведение. Отношение IS-A («является»).

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def move(self):
        print("Животное передвигается")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def bark(self):
        print("Гав")

dog = Dog("Rex", "Labrador")
dog.move()
dog.bark()
```

Если наследник не объявляет __init__, используется унаследованный инициализатор. Если объявляет, родительский __init__ автоматически не вызывается. super() обращается к следующему классу по MRO; применим и в обычных методах.

#### Приватные атрибуты

```python
class Parent:
    def __init__(self):
        self.__value = 100

    def get_value(self):
        return self.__value

class Child(Parent):
    pass

obj = Child()
print(obj.get_value())  # 100
print(obj.__dict__)     # {'_Parent__value': 100}
```

Name mangling преобразует __value в _Parent__value внутри Parent, а внутри Child — в _Child__value. К преобразованному имени можно обратиться явно. Атрибуты экземпляра создаются при выполнении соответствующего инициализатора.

#### Множественное наследование и MRO

```python
class A:
    def show(self):
        print("A")

class B:
    def show(self):
        print("B")

class C(A, B):
    pass

C().show()  # A
print(C.mro())  # C, A, B, object (список классов)
```

MRO — порядок разрешения методов. Python использует C3-линеаризацию для определения порядка поиска по всей иерархии. object — общий базовый класс Python 3. __dict__ имеется не у всех объектов.

### 2. Полиморфизм

Общий интерфейс, разные реализации поведения.

```python
class Animal:
    def speak(self):
        print("Звук животного")

class Cat(Animal):
    def speak(self):
        print("Мяу")

class Dog(Animal):
    def speak(self):
        print("Гав")

for animal in [Cat(), Dog(), Cat()]:
    animal.speak()
```

#### Переопределение и перегрузка

| Понятие | Смысл | Python |
|---|---|---|
| Overriding | Замена реализации у наследника | Поддерживается |
| Overloading | Разные реализации по сигнатурам | Нет обычной перегрузки как в Java |

Повторное определение метода с тем же именем заменяет предыдущее. Аналогичное перегрузке поведение можно организовать через аргументы по умолчанию или *args.

```python
class Calculator:
    def add(self, a, b, c=0):
        return a + b + c
```

#### Duck Typing — утиная типизация

Объект используется по поддерживаемому поведению. Наследование необязательно.

```python
class Dog:
    def speak(self):
        print("Гав")

class Robot:
    def speak(self):
        print("Привет")

def make_speak(obj):
    obj.speak()

make_speak(Dog())
make_speak(Robot())
```

Если объект не поддерживает нужную операцию, при вызове возможна ошибка.

### 3. Абстракция

Абстракция выделяет существенные характеристики и скрывает детали реализации. Абстрактный класс — один из инструментов абстракции, задающий общий интерфейс.

```python
from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def speak(self):
        pass

    def get_name(self):
        return self.name

class Dog(Animal):
    def speak(self):
        print("Гав")

dog = Dog("Rex")
print(dog.get_name())
dog.speak()
# Animal("Rex")  # TypeError
```

- ABC — базовый класс для объявления абстрактных классов.
- @abstractmethod — декоратор абстрактного метода.
- Нельзя создать экземпляр класса с оставшимися абстрактными методами.
- Абстрактный класс может иметь __init__, обычные методы и атрибуты.
- Само наследование от ABC без абстрактных методов не запрещает создание экземпляра.

В аналитике общий класс Report может задавать обязательный generate(), а наследники — разные виды отчётов.

### 4. Композиция

Сильное отношение целого и части (HAS-A). Объект содержит другие объекты и управляет ими как составными частями.

```python
class Engine:
    def start(self):
        print("Двигатель запущен")

class Car:
    def __init__(self):
        self.engine = Engine()

    def start(self):
        self.engine.start()

car = Car()
car.start()
```

Car содержит Engine как составную часть.

#### Пример из аналитики

```python
class Calculator:
    def get_revenue(self, orders):
        return sum(orders)

    def get_average(self, orders):
        if not orders:
            return None
        return sum(orders) / len(orders)

class Report:
    def __init__(self, orders):
        self.orders = orders
        self.calculator = Calculator()

    def generate(self):
        return {
            "revenue": self.calculator.get_revenue(self.orders),
            "average": self.calculator.get_average(self.orders)
        }

print(Report([1000, 2000, 3000]).generate())
# {'revenue': 6000, 'average': 2000.0}
```

### 5. Агрегация

Слабое отношение целого и части (HAS-A): части могут существовать независимо от целого.

```python
class Student:
    def __init__(self, name):
        self.name = name

class University:
    def __init__(self, name):
        self.name = name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

student1 = Student("Ivan")
student2 = Student("Alex")
university = University("MAI")
university.add_student(student1)
university.add_student(student2)

del university
print(student1.name)  # Ivan
print(student2.name)  # Alex
```

Университет хранит ссылки на независимые объекты студентов.

| Отношение | Смысл | Пример |
|---|---|---|
| Наследование | IS-A | Собака — животное |
| Композиция | HAS-A, сильное владение | Дом — комнаты |
| Агрегация | HAS-A, независимые части | Университет — студенты |

В UML композиция обозначается закрашенным ромбом, агрегация — незакрашенным. В Python нет специального синтаксиса для этих отношений. Создание части внутри __init__ и передача готовой части извне — распространённые способы реализации. Различие определяется архитектурой и владением. del удаляет привязку имени, а объект может существовать, пока на него остаются ссылки.

### 6. Краткое повторение

- Инкапсуляция: объединение состояния и поведения, контролируемый интерфейс.
- Наследование: расширение существующего класса.
- Полиморфизм: общий интерфейс, разные реализации.
- Абстракция: существенные характеристики вместо деталей реализации.
- Композиция и агрегация: отношения целого и части с разной степенью владения.
- super(): следующий класс по MRO.
- Duck Typing: важна поддержка необходимого поведения.
