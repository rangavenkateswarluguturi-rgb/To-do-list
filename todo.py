tasks = []

# Load tasks from file
try:
    f = open("todo.txt", "r")
    for line in f:
        tasks.append(line.strip())
    f.close()
except FileNotFoundError:
    pass

while True:
    print("\n1. Add Task")
    print("2. Remove Task")
    print("3. View Tasks")
    print("4. Exit")

    choice = int(input("Enter the choice: "))

    if choice == 1:
        task = input("Enter the task: ")

        if task not in tasks:
            tasks.append(task)

            f = open("todo.txt", "a")
            f.write(task + "\n")
            f.close()

            print("Task added successfully!")
        else:
            print("Task already available!")

    elif choice == 2:
        task = input("Enter the task to remove: ")

        if task in tasks:
            tasks.remove(task)

            f = open("todo.txt", "w")
            for t in tasks:
                f.write(t + "\n")
            f.close()

            print("Task removed successfully!")
        else:
            print("Task not available!")

    elif choice == 3:
        if len(tasks) == 0:
            print("List is empty!")
        else:
            print("\nTasks:")
            for task in tasks:
                print(task)

    elif choice == 4:
        print("Exiting...")
        break

    else:
        print("Invalid choice!")