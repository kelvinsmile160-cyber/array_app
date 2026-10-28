import numpy as np

state = {"width": None, "height": None, "array": None}


def read_positive_int(prompt):
    while True:
        value = input(prompt).strip()
        if value.isdigit() and int(value) > 0:
            return int(value)
        print("Error: enter a positive integer.")


def read_int(prompt):
    while True:
        value = input(prompt).strip()
        try:
            return int(value)
        except ValueError:
            print("Error: enter an integer.")


def input_size():
    print("\n--- Enter array size ---")
    state["width"] = read_positive_int("Width (number of columns): ")
    state["height"] = read_positive_int("Height (number of rows): ")
    state["array"] = None
    print(f"Size set: {state['height']} rows x {state['width']} columns")


def create_manual():
    height, width = state["height"], state["width"]
    arr = np.zeros((height, width), dtype=int)
    for i in range(height):
        for j in range(width):
            arr[i, j] = read_int(f"Enter element [{i}][{j}]: ")
    state["array"] = arr
    print("Array created manually.")


def create_auto():
    height, width = state["height"], state["width"]
    state["array"] = np.random.randint(0, 101, size=(height, width))
    print("Array created automatically (random numbers 0-100).")


def create_array():
    if state["width"] is None:
        print("Error: set the array size first (menu item 1).")
        return

    while True:
        print("\n--- Create array ---")
        print("1. Manually")
        print("2. Automatically")
        print("3. Back")
        choice = input("Choose an item (1-3): ").strip()

        if choice == "1":
            create_manual()
            print(state["array"])
        elif choice == "2":
            create_auto()
            print(state["array"])
        elif choice == "3":
            return
        else:
            print("Invalid choice. Enter a number from 1 to 3.")


def view_array():
    if state["array"] is None:
        print("Error: the array has not been created yet (menu item 2).")
        return

    print(f"\n--- Array ({state['height']} rows x {state['width']} columns) ---")
    for row in state["array"]:
        print(" ".join(f"{x:4d}" for x in row))


# ---------- Functions (variant 18: tasks 4, 8, 12, 20, 29) ----------

def func_a():
    print("Not implemented yet")


def func_b():
    print("Not implemented yet")


def func_c():
    print("Not implemented yet")


def func_d():
    print("Not implemented yet")


def func_e():
    print("Not implemented yet")


def run_functions():
    if state["array"] is None:
        print("Error: the array has not been created yet (menu item 2).")
        return

    actions = {"a": func_a, "b": func_b, "c": func_c, "d": func_d, "e": func_e}

    while True:
        print("\n--- Functions ---")
        print("a. Sum of elements with both odd indices")
        print("b. Sum of anti-diagonal and product of main diagonal")
        print("c. Count of positive elements above the main diagonal")
        print("d. Row with the largest sum of elements")
        print("e. Replace elements smaller than the first row sum with that sum")
        print("0. Back")
        choice = input("Choose an item (a-e or 0): ").strip().lower()

        if choice == "0":
            return
        elif choice in actions:
            actions[choice]()
        else:
            print("Invalid choice. Enter a letter from a to e, or 0.")


def show_menu():
    print("\n=== Main menu ===")
    print("1. Enter array size")
    print("2. Create array")
    print("3. View array")
    print("4. Run functions")
    print("5. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose an item (1-5): ").strip()

        if choice == "1":
            input_size()
        elif choice == "2":
            create_array()
        elif choice == "3":
            view_array()
        elif choice == "4":
            run_functions()
        elif choice == "5":
            print("Not implemented yet")
        else:
            print("Invalid choice. Enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
