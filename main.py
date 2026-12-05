from time_capsule import TimeCapsuleManager, DATA_FILE

def main():
    manager = TimeCapsuleManager()
    manager.load_capsules()

    while True:
        print("\n===== TIME CAPSULE =====")
        print("1. Create a capsule")
        print("2. View all capsules")
        print("3. Open a capsule")
        print("4. Next capsule to unlock")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            title = input("Enter title: ").strip()
            message = input("Enter message: ").strip()
            unlock_text = input("Enter unlock date (DD-MM-YYYY): ").strip()
            manager.create_capsule(title, message, unlock_text)

        elif choice == "2":
            manager.view_all_capsules()

        elif choice == "3":
            title = input("Enter title: ").strip()
            manager.open_capsule(title)

        elif choice == "4":
            manager.show_next_capsule()

        elif choice == "5":
            manager.save_capsules()
            print(f"Capsules saved to {DATA_FILE}. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")

if __name__ == "__main__":
    main()
