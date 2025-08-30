class Point:
    def __new__(cls, *args, **kwargs):
        print(f"Вызов __new__ для {str(cls)}")
        return super().__new__(cls)

    def __init__(self, x: float = 0.0, y: float = 0.0):
        print(f"Вызов __init__ для {str(self)}")
        self.x = x
        self.y = y


class DataBase:
    """Database with Singleton."""

    __instance = None
    __initialized = False

    def __new__(cls, *args, **kwargs):
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
        return cls.__instance

    def __init__(self, name, host, password):
        if self.__class__.__initialized:
            return
        self.name = name
        self.host = host
        self.password = password
        self.__class__.__initialized = True
