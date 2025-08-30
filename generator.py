def handler():
    print("ready")
    try:
        while True:
            try:
                x = yield  # ждём данные
                print("got:", x)
            except ValueError:
                print("bad value, skip")
    finally:
        print("closing handler...")


g = handler()

# 1. Запускаем генератор
next(g)  # -> "ready"

# 2. Отправляем нормальные данные
g.send(10)  # -> got: 10
g.send(20)  # -> got: 20

# 3. Отправляем "ошибку" вместо данных
g.throw(ValueError)  # -> bad value, skip

# 4. Завершаем работу генератора
g.close()  # -> closing handler...
