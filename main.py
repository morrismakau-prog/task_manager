import task_utils
import validation

def main():
    while True:
        print("\nTask Manager")
        print("1. Add task")
        print("2. Mark task as complete")
        print("3. View pending tasks")
        print("4. Track progress")
        print("5. Exit")
        
        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter task title: ")
            is_valid, error = validation.validate_task_title(title)
            if not is_valid:
                print(f"Error: {error}")
                continue

            description = input("Enter task description: ")
            is_valid, error = validation.validate_task_description(description)
            if not is_valid:
                print(f"Error: {error}")
                continue

            due_date = input("Enter due date (YYYY-MM-DD): ")
            is_valid, error = validation.validate_due_date(due_date)
            if not is_valid:
                print(f"Error: {error}")
                continue

            task_utils.add_task(title, description, due_date)

        elif choice == "2":
            task_utils.view_pending_tasks()
            try:
                index = int(input("Enter the index number of the task to mark complete: "))
                task_utils.mark_task_as_complete(index)
            except ValueError:
                print("Error: Please enter a valid number.")

        elif choice == "3":
            task_utils.view_pending_tasks()

        elif choice == "4":
            progress = task_utils.calculate_progress()
            print(f"Progress: {progress:.2f}%")

        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-5.")

if __name__ == "__main__":
    main()