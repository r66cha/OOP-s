class Point:

    __slots__ = ("x", "y")  # ограничиваем допустимые атрибуты

    def __init__(self, x: float, y: float):
        """Инициализатор объекта."""
        self.x = x
        self.y = y

    def __eq__(self, other):
        """Срабатывает при сравнении объектов."""
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        """Задает общий хэш внутренним свойствам объекта."""
        return hash((self.x, self.y))


class FRange:
    def __init__(
        self,
        start: float = 0.0,
        stop: float = 0.0,
        step: float = 1.0,
    ):
        """Инициализатор объекта."""

        self.start = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        self.value = self.start - self.step
        return self

    def __next__(self):
        """Возвращает следующий элемент последовательности."""

        if self.value + self.step < self.stop:
            self.value += self.step
            return self.value

        else:
            raise StopIteration


class FRange2D:
    def __init__(
        self,
        start: float = 0.0,
        stop: float = 0.0,
        step: float = 1.0,
        rows: int = 5,
    ):
        self.rows = rows
        self.fr = FRange(start, stop, step)

    def __iter__(self):
        self.value = 0
        return self

    def __next__(self):
        if self.value < self.rows:
            self.value += 1
            return iter(self.fr)
        else:
            raise StopIteration


class FileWriter:
    def __init__(self, filename: str, mode: str = "w"):
        """Инициализатор объекта. Принимает имя файла и режим открытия."""
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        """Срабатывает при входе в контекст (with).
        Открывает файл и возвращает его объект.
        """
        self.file = open(self.filename, self.mode, encoding="utf-8")
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Срабатывает при выходе из контекста (with).
        Закрывает файл и обрабатывает возможные исключения.
        """
        if exc_type:
            print(f"Произошла ошибка: {exc_type.__name__}, {exc_val}")
        if self.file:
            self.file.close()
        # Если ошибка была — пробрасываем её дальше (возвращаем False)
        return False


# Использование:
with FileWriter("example.txt") as f:
    f.write("Привет, Руслан!\n")
    f.write("Это пример работы контекстного менеджера.\n")
