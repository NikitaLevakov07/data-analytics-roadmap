# 5. Наследование: Employee и наследники Analyst, Developer.
# Использовать super(), добавить собственные атрибуты и методы.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def get_info(self):
        return f"name: {self.name}, salary: {self.salary}"

    def get_annual_salary(self):
        return self.salary * 12

class Analyst(Employee):
    def __init__(self, name, salary, tools):
        super().__init__(name, salary)
        self.tools = tools

    def add_tool(self, tool):
        self.tools.append(tool)

    def get_tools(self):
        return self.tools

class Developer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language

    def change_language(self, language):
        self.language = language

analyst = Analyst("Ivan", 100000, ["Python", "SQL"])
developer = Developer("Alex", 150000, "Java")
print(analyst.get_info())
print(developer.get_info())
print(analyst.get_annual_salary())
print(developer.get_annual_salary())
analyst.add_tool("DataLens")
print(analyst.get_tools())
developer.change_language("C++")
print(developer.language)


# 6. Полиморфизм: переопределить скидку для разных покупателей.
# Расчёт итоговой цены реализовать только в родительском классе.

class Customer:
    def __init__(self, name):
        self.name = name

    def get_discount(self):
        return 0

    def calculate_price(self, price):
        return price * (1 - self.get_discount() / 100)

class RegularCustomer(Customer):
    def get_discount(self):
        return 5

class PremiumCustomer(Customer):
    def get_discount(self):
        return 15

class VIPCustomer(Customer):
    def get_discount(self):
        return 25

customers = [
    Customer("Ivan"),
    RegularCustomer("Alex"),
    PremiumCustomer("Maria"),
    VIPCustomer("Dmitry")
]

for i in customers:
    print(f"{i.name}: {i.get_discount()}%, {i.calculate_price(10000)}")


# 7. Абстракция: DataSource с обычным get_name и абстрактным
# load_data. Реализовать три источника данных.

from abc import ABC, abstractmethod

class DataSource(ABC):
    def __init__(self, name):
        self.name = name

    def get_name(self):
        return self.name

    @abstractmethod
    def load_data(self):
        pass

class CSVSource(DataSource):
    def load_data(self):
        return "Loading data from CSV"

class SQLSource(DataSource):
    def load_data(self):
        return "Loading data from SQL"

class APISource(DataSource):
    def load_data(self):
        return "Loading data from API"

sources = [
    CSVSource("Sales"),
    SQLSource("Customers"),
    APISource("Events")
]

for source in sources:
    print(source.get_name(), source.load_data())

# DataSource("Test")  # TypeError


# 8. Композиция: SalesReport создаёт Calculator внутри себя
# и делегирует ему вычисление суммы, среднего и максимума.

class Calculator:
    def calculate_sum(self, data):
        return sum(data)

    def calculate_average(self, data):
        return sum(data) / len(data)

    def calculate_max(self, data):
        return max(data)

class SalesReport:
    def __init__(self, name, sales):
        self.name = name
        self.sales = sales
        self.calculator = Calculator()

    def add_sale(self, amount):
        self.sales.append(amount)

    def generate_report(self):
        return {
            "name": self.name,
            "revenue": self.calculator.calculate_sum(self.sales),
            "average": self.calculator.calculate_average(self.sales),
            "maximum": self.calculator.calculate_max(self.sales)
        }

report = SalesReport("December", [1000, 2000, 3000])
print(report.generate_report())
report.add_sale(4000)
print(report.generate_report())


# 9. Агрегация: Department хранит независимо созданных аналитиков.
# Добавление, удаление, сумма зарплат, количество и список имён.
# После удаления аналитик продолжает существовать.
# Отдельный класс Analyst для этого упражнения.

class Analyst:
    def __init__(self, name, salary, specialization):
        self.name = name
        self.salary = salary
        self.specialization = specialization

    def get_info(self):
        return f"name: {self.name}, salary: {self.salary}, specialization: {self.specialization}"

class Department:
    def __init__(self, name):
        self.name = name
        self.analysts = []

    def add_analyst(self, analyst):
        self.analysts.append(analyst)

    def remove_analyst(self, analyst):
        self.analysts.remove(analyst)

    def get_total_salary(self):
        return sum([analyst.salary for analyst in self.analysts])

    def get_analyst_count(self):
        return len(self.analysts)

    def get_analysts(self):
        return [analyst.name for analyst in self.analysts]

analyst1 = Analyst("Ivan", 100000, "Product Analyst")
analyst2 = Analyst("Alex", 150000, "Data Science")
analyst3 = Analyst("Maria", 120000, "BI Analyst")

department = Department("Analytics")
department.add_analyst(analyst1)
department.add_analyst(analyst2)
department.add_analyst(analyst3)

print(department.get_total_salary())
print(department.get_analyst_count())
print(department.get_analysts())

department.remove_analyst(analyst2)
print(analyst2.get_info())
print(department.get_total_salary())
print(department.get_analyst_count())


# 10. Утиная типизация: три независимых экспортера с методом
# export(data). Общая функция вызывает его без проверки типов.

class CSVExporter:
    def __init__(self, filename):
        self.filename = filename

    def export(self, data):
        return f"Exported {len(data)} records to {self.filename}"

class JSONExporter:
    def __init__(self, filename):
        self.filename = filename

    def export(self, data):
        return f"Exported {len(data)} records to {self.filename}"

class DatabaseExporter:
    def __init__(self, table_name):
        self.table_name = table_name

    def export(self, data):
        return f"Exported {len(data)} records to table {self.table_name}"

def export_report(exporter, data):
    return exporter.export(data)

data = [1000, 2000, 3000]

exporters = [
    CSVExporter("sales.csv"),
    JSONExporter("sales.json"),
    DatabaseExporter("sales")
]

for exporter in exporters:
    print(export_report(exporter, data))
