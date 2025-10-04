# Принцип єдиного обов'язку (Single Responsibility Principle - SRP)
class User:
    def __init__(self, name: str, age: int, user_id: int) -> None:

        self.name = name
        self.age = age
        self.user_id = user_id

    def new_name(self, new_name: str) -> None:
        self.name = new_name
        print(f"now user name is {self.name}")

    def new_age(self, new_age: int) -> None:
        self.age = new_age
        print(f"now age is {self.age}")


user1 = User("stepanets", 36, 1)
print(f"user with id {user1.user_id} is {user1.name}, age is {user1.age}")
user1.new_name("sasha")
user1.new_age(37)
print(f"user with id {user1.user_id} is {user1.name}, age is {user1.age}")


#Принцип відкритості/закритості (Open/Closed Principle - OCP)

from abc import ABC, abstractmethod
import math

# Абстрактный класс (интерфейс) Shape
class Shape(ABC):
    @abstractmethod
    def calculate_area(self) -> float:
        pass

# Класс "Коло" (Circle)
class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def calculate_area(self) -> float:
        return math.pi * (self.radius ** 2)

# Класс "Прямокутник" (Rectangle)
class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def calculate_area(self) -> float:
        return self.width * self.height

# Класс, который вычисляет площадь фигуры (не модифицируя сами классы!)
class AreaCalculator:
    @staticmethod
    def get_area(shape: Shape) -> float:
        return shape.calculate_area()

# Создаём фигуры
circle = Circle(5)
rectangle = Rectangle(4, 6)

# Вычисляем площади
print(f"Площадь круга: {AreaCalculator.get_area(circle):.2f}")
print(f"Площадь прямоугольника: {AreaCalculator.get_area(rectangle):.2f}")

#Для принципа Liskov Substitution Principle (LSP)
class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass


# Класс для круга
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return math.pi * self.radius ** 2


# Класс для квадрата
class Square(Shape):
    def __init__(self, side):
        self.side = side

    def calculate_area(self):
        return self.side ** 2


# Метод для вычисления площади любого объекта Shape
def print_area(shape: Shape):
    print(f"Площадь фигуры: {shape.calculate_area()}")


# Создаем объекты
circle = Circle(5)
square = Square(4)

# Проверка
print_area(circle)  # Площадь круга
print_area(square)  # Площадь квадрата


#Принцип інтерфейсу користувача (Interface Segregation Principle - ISP)

from abc import ABC, abstractmethod


# Интерфейсы
class Printer(ABC):
    @abstractmethod
    def print_document(self, document):
        pass


class Scanner(ABC):
    @abstractmethod
    def scan_document(self):
        pass


class Copier(ABC):
    @abstractmethod
    def copy_document(self):
        pass


# Класс Принтера, реализующий только методы печати
class PrinterDevice(Printer):
    def print_document(self, document):
        print(f"Печать документа: {document}")


# Класс Сканера, реализующий только методы сканирования
class ScannerDevice(Scanner):
    def scan_document(self):
        print("Сканирование документа")


# Класс МФУ, который реализует печать, сканирование и копирование
class MultiFunctionPrinter(Printer, Scanner, Copier):
    def print_document(self, document):
        print(f"Печать документа: {document}")

    def scan_document(self):
        print("Сканирование документа")

    def copy_document(self):
        print("Копирование документа")


# Тестирование
printer = PrinterDevice()
printer.print_document("Документ 1")

scanner = ScannerDevice()
scanner.scan_document()

mfp = MultiFunctionPrinter()
mfp.print_document("Документ 2")
mfp.scan_document()
mfp.copy_document()



#Принцип залежностей (Dependency Inversion Principle - DIP)

from abc import ABC, abstractmethod

# Абстракция для двигателя
class Engine(ABC):
    @abstractmethod
    def start(self):
        pass

# Конкретная реализация двигателя
class PetrolEngine(Engine):
    def start(self):
        print("Petrol engine starting...")

class ElectricEngine(Engine):
    def start(self):
        print("Electric engine starting...")

# Класс машины зависит от абстракции, а не от конкретной реализации
class Car:
    def __init__(self, engine: Engine):
        self.engine = engine  # Используем абстракцию, а не конкретную реализацию

    def start(self):
        self.engine.start()  # Зависимость от абстракции
        print("Car is starting...")

# Инжекции зависимостей
petrol_engine = PetrolEngine()
electric_engine = ElectricEngine()

# Теперь мы можем подставлять любую реализацию двигателя, не изменяя код Car
car1 = Car(petrol_engine)
car1.start()  # Использует бензиновый двигатель

car2 = Car(electric_engine)
car2.start()  # Использует электрический двигатель
