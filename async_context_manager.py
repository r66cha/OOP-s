import aiofiles


class AsyncFileWriter:
    def __init__(self, filename: str, mode: str = "w"):
        """Инициализатор объекта. Принимает имя файла и режим открытия."""
        self.filename = filename
        self.mode = mode
        self.file = None

    async def __aenter__(self):
        """Срабатывает при входе в асинхронный контекст (async with).
        Открывает файл асинхронно и возвращает его объект.
        """
        self.file = await aiofiles.open(self.filename, self.mode, encoding="utf-8")
        return self.file

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Срабатывает при выходе из контекста.
        Закрывает файл асинхронно.
        """
        if exc_type:
            print(f"Произошла ошибка: {exc_type.__name__}, {exc_val}")
        if self.file:
            await self.file.close()
        # Возвращаем False, чтобы исключения пробрасывались дальше
        return False


# Использование:
import asyncio


async def main():
    async with AsyncFileWriter(filename="file.txt", mode="w") as f:
        await f.write("Привет, Руслан!\n")
        await f.write("Асинхронный контекстный менеджер работает.\n")


asyncio.run(main())
