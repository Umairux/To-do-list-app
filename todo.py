tasks = []

while True:
    print("\n=== To Do List ===")
    print("1. Add task")
    print("2. View tasks")
    print("3. Delete task")
    print("4. Exit")

    choice = (input("Enter your choice: "))

    if choice == "1":
        task = input("Enter your task: ")
        tasks.append(task)
        print("Task Added!")

    elif choice == "2":
         if len(tasks) == 0:
            print("No tasks found!")

         else:
            print("\n Your tasks:")
            for index, task in enumerate(tasks, start = 1):
                 print(f"{index}. {task}")

    elif choice == "3":
        if len(tasks)== 0:
             print("No task to delete!")

        else:
             print("\nYour tasks:")
             for index, task in enumerate(tasks, start = 1):
                print(f"{index}. {task}")

             delete_num = int(input("Enter task number to delete:"))

             if 1 <= delete_num <= len(tasks):
                removed_task = tasks.pop(delete_num - 1)
                print(f"Deleted:, {removed_task}")
    
             else:
                 print("Invalid task number!")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
         print("Invalid choice")