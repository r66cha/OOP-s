class AutoMethodMeta(type):
    def __new__(cls, name, bases, dct):
        # добавляем метод say_hello во все классы
        dct["say_hello"] = lambda self: f"Привет от {self.__class__.__name__}"
        return super().__new__(cls, name, bases, dct)


class MyClass(metaclass=AutoMethodMeta):
    pass


class AnotherClass(metaclass=AutoMethodMeta):
    pass


a = MyClass()
b = AnotherClass()

print(a.say_hello())  # Привет от MyClass
print(b.say_hello())  # Привет от AnotherClass
