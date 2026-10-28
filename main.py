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
            print("Not implemented yet")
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
