import numpy as np

state = {"width": None, "height": None, "array": None}


def read_positive_int(prompt):
    while True:
        value = input(prompt).strip()
        if value.isdigit() and int(value) > 0:
            return int(value)
        print("Ошибка: введите целое положительное число.")


def read_int(prompt):
    while True:
        value = input(prompt).strip()
        try:
            return int(value)
        except ValueError:
            print("Ошибка: введите целое число.")


def input_size():
    print("\n--- Ввод размера массива ---")
    state["width"] = read_positive_int("Ширина (количество столбцов): ")
    state["height"] = read_positive_int("Высота (количество строк): ")
    state["array"] = None
    print(f"Размер задан: {state['height']} строк x {state['width']} столбцов")


def create_manual():
    height, width = state["height"], state["width"]
    arr = np.zeros((height, width), dtype=int)
    for i in range(height):
        for j in range(width):
            arr[i, j] = read_int(f"Введите элемент [{i}][{j}]: ")
    state["array"] = arr
    print("Массив создан вручную.")


def create_auto():
    height, width = state["height"], state["width"]
    state["array"] = np.random.randint(0, 101, size=(height, width))
    print("Массив создан автоматически (случайные числа от 0 до 100).")


def create_array():
    if state["width"] is None:
        print("Ошибка: сначала задайте размер массива (пункт меню 1).")
        return

    while True:
        print("\n--- Создание массива ---")
        print("1. Вручную")
        print("2. Автоматически")
        print("3. Назад")
        choice = input("Выберите пункт (1-3): ").strip()

        if choice == "1":
            create_manual()
            print(state["array"])
        elif choice == "2":
            create_auto()
            print(state["array"])
        elif choice == "3":
            return
        else:
            print("Неверный выбор. Введите число от 1 до 3.")


def view_array():
    if state["array"] is None:
        print("Ошибка: массив ещё не создан (пункт меню 2).")
        return

    print(f"\n--- Массив ({state['height']} строк x {state['width']} столбцов) ---")
    for row in state["array"]:
        print(" ".join(f"{x:4d}" for x in row))


# ---------- Функции (вариант 18: задания 4, 8, 12, 20, 29) ----------

def func_a():
    arr = state["array"]
    sub = arr[1::2, 1::2]
    if sub.size == 0:
        print("Нет элементов, у которых оба индекса нечётные (массив слишком мал).")
        return
    print("Элементы с нечётными индексами строки и столбца:")
    for i in range(1, arr.shape[0], 2):
        for j in range(1, arr.shape[1], 2):
            print(f"  [{i}][{j}] = {arr[i, j]}")
    print(f"Сумма: {int(sub.sum())}")


def func_b():
    arr = state["array"]
    n, m = arr.shape
    if n != m:
        print("Ошибка: для работы с диагоналями массив должен быть квадратным (ширина = высота).")
        return

    main_diag = [int(arr[i, i]) for i in range(n)]
    anti_diag = [int(arr[i, n - 1 - i]) for i in range(n)]

    product = 1
    for x in main_diag:
        product *= x

    print(f"Главная диагональ: {main_diag}")
    print(f"Побочная диагональ: {anti_diag}")
    print(f"Сумма элементов побочной диагонали: {sum(anti_diag)}")
    print(f"Произведение элементов главной диагонали: {product}")


def func_c():
    arr = state["array"]
    n, m = arr.shape
    if n != m:
        print("Ошибка: для работы с диагоналями массив должен быть квадратным (ширина = высота).")
        return

    above = [int(arr[i, j]) for i in range(n) for j in range(i + 1, n)]
    if not above:
        print("Выше главной диагонали нет элементов (массив слишком мал).")
        return

    positive = [x for x in above if x > 0]
    print(f"Элементы выше главной диагонали: {above}")
    print(f"Количество положительных элементов: {len(positive)}")


def func_d():
    arr = state["array"]
    sums = [int(row.sum()) for row in arr]

    print("Суммы элементов по строкам:")
    for i, s in enumerate(sums):
        print(f"  Строка {i}: {s}")

    best = max(range(len(sums)), key=lambda i: sums[i])
    print(f"Строка с наибольшей суммой: {best} (сумма = {sums[best]})")
    print(f"Элементы строки: {[int(x) for x in arr[best]]}")


def func_e():
    arr = state["array"]
    first_row_sum = int(arr[0].sum())
    result = arr.copy()
    result[result < first_row_sum] = first_row_sum

    print(f"Сумма элементов первой строки: {first_row_sum}")
    print("Исходный массив:")
    for row in arr:
        print(" ".join(f"{x:4d}" for x in row))
    print("Массив после замены:")
    for row in result:
        print(" ".join(f"{x:4d}" for x in row))


def run_functions():
    if state["array"] is None:
        print("Ошибка: массив ещё не создан (пункт меню 2).")
        return

    actions = {"a": func_a, "b": func_b, "c": func_c, "d": func_d, "e": func_e}

    while True:
        print("\n--- Функции ---")
        print("a. Сумма элементов, у которых оба индекса нечётные")
        print("b. Сумма элементов побочной диагонали и произведение элементов главной диагонали")
        print("c. Количество положительных элементов выше главной диагонали")
        print("d. Строка с наибольшей суммой элементов")
        print("e. Замена элементов, меньших суммы первой строки, на эту сумму")
        print("0. Назад")
        choice = input("Выберите пункт (a-e или 0): ").strip().lower()

        if choice == "0":
            return
        elif choice in actions:
            actions[choice]()
        else:
            print("Неверный выбор. Введите букву от a до e или 0.")


def show_menu():
    print("\n=== Главное меню ===")
    print("1. Ввод размера массива")
    print("2. Создание массива")
    print("3. Просмотр массива")
    print("4. Выполнение функций")
    print("5. Выход")


def main():
    while True:
        show_menu()
        choice = input("Выберите пункт (1-5): ").strip()

        if choice == "1":
            input_size()
        elif choice == "2":
            create_array()
        elif choice == "3":
            view_array()
        elif choice == "4":
            run_functions()
        elif choice == "5":
            print("Программа завершена. До свидания!")
            break
        else:
            print("Неверный выбор. Введите число от 1 до 5.")


if __name__ == "__main__":
    main()
