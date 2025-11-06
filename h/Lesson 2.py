class Student:

    #__init__ - метод инициализации объекта класса
    def __init__(self, name: str, age: int = 18) -> None:
        self.name = name
        self.age = age
        self.group = "itam_py"

    # обычный метод класса, то есть функция, которая первым аргуметом всегда принимает на вход объект класса
    def get_age(self) -> int:
        return self.age
artem = Student("Artem", 25)
print(artem.get_age())



class Student:
    def __init__(self, name, age=18):
        self.name = name
        self.age = age
        self.marks = [5, 3, 5]
    # Dunder или magic метрды - методы с двумя _ в начале и в конце
    # Эти методы обладают "магическими свойствами"

    #__str__ - применяется к объекту при вызове str от него, например, при принте этого объекта
    def __str__(self) -> str:
        return f'{self.name}, {self.age} years'
yaroslav = Student("Yaroslav", 18)
print(yaroslav)

class Student:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age
        print("Не только студент...")
    def __str__(self):
        return f'{self.name}, {self.age} years'
    def get_age(self):
        return self.age
class Graduate(Student): # дочерний класс, наследуется от Student
    def __init__(self, name: str, age: int, diploma_mark: int):
        super().__init__(name, age) # Вызывает конструктор родителя (Student)
        self.diploma_mark = diploma_mark
        print('... но и выпускник')
    def __str__(self): # переопределение метода
        return f'Выпускник {self.name}, {self.age} года'
artem = Graduate("Artem", 23, 5)
print(artem)
artem.get_age()

# ИНКАПСУЛЯЦИЯ
class Student:
    def __init__(self, name: str, age: int = 18):
        self.name = name
        self.age = age
        # Если мы поставим __ перед названием аттрибута класса, то не сможем к нему обратиться нигде кроме как изнутри этого класса
        self.__course_points = 0 # нельзя обратиться извне класса, сделано для защиты и невозможности случайного изменения
    def get_course_mark(self):
        return self.__course_points
    def set_course_points(self, points):
        if points < 0:
            return
        self.__course_points = points #Позволяет изменять приватный атрибут контролируемо
andrew = Student("Andrew")
(andrew.set_course_points(33))
print(andrew.get_course_mark())

# DATACLASS
from dataclasses import dataclass
@dataclass
class User:
    id: int
    name: str
    balance: int
    def has_money(self) -> bool:
        return self.balance > 0
user_a = User(id = 0, name = "Peter", balance = 10)
print(user_a.has_money())

# ДЕКОРАТОРЫ - это объект, который расширяет возможности функции, не меняя её исходный код
# Принцип работы декоратора:
# 1. Принимает функцию как аргумент
# 2. Объявляет новую функцию, которая расширяет функцию-аргумент
# 3. Возвращает новую функцию в качестве объекта.

def counter(f):
    # f - это сама функция, что мы декорируем
    count = 0
    def decorated (name):
        # переменная total объявлена нелокальной для доступа из внутренней функции
        # Такой подход называется "замыкание"
        nonlocal count
        count += 1
        print(count)
        return f(name)
    # возвращаем новую функцию как объект
    return decorated
@counter # ← Python автоматически делает: hello = counter(hello)
def hello(name:str) -> str:
    return f'Hello {name}'
print(hello("Peter"))

import time
from typing import Callable, Any
import random

def timer(f):
    # Объявляем функцию, которая расширяет функционал f
    def decorated(name):
        # Переменная total объявлена нелокальной для доступа из внутренней функции
        t0 = time.monotonic()
        # Возвращаем значение исходной функции и дополнительно total
        result = f(name)

        print(time.monotonic() - t0)

        return result

        # Возвращаем новую функцию как объект

    return decorated

@timer
def hello(name: str) -> str:
    time.sleep(random.randint(0, 10) / 100)
    return f"Привет, {name}!"
