tasks = []

while True:
    print("\n--- TO DO LIST---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")


    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter a task: ")
        tasks.append(task)
        print("Task added!")

    elif choice == "2":
        print("\nYour Tasks:")
        for i, task in enumerate(tasks):
            print(f"{i + 1}. {task}") 

    elif choice == "3":
        task_num = int(input("Enter task number to remove: "))
        tasks.pop(task_num - 1)
        print("Task removed!") 

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")                