state = {"width": None, "height": None, "array": None}


def read_positive_int(prompt):
    while True:
        value = input(prompt).strip()
        if value.isdigit() and int(value) > 0:
            return int(value)
        print("Error: enter a positive integer.")


def input_size():
    print("\n--- Enter array size ---")
    state["width"] = read_positive_int("Width (number of columns): ")
    state["height"] = read_positive_int("Height (number of rows): ")
    state["array"] = None
    print(f"Size set: {state['height']} rows x {state['width']} columns")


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
            print("Not implemented yet")
        elif choice == "3":
            print("Not implemented yet")
        elif choice == "4":
            print("Not implemented yet")
        elif choice == "5":
            print("Not implemented yet")
        else:
            print("Invalid choice. Enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
