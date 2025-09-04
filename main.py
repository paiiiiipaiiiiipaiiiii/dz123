while True:
    try:
        expr = input("Введите выражение: ")
        if expr.lower() in ("exit", "quit"):  # Выход по команде
            print("Выход из калькулятора.")
            break
        result = eval(expr)
        print(result)
    except Exception as e:
        print(f"Ошибка: {e}")
w