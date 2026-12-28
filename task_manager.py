tasks = []
number = 0
while True:
    print("\nDaily Task Manager")
    print("1. Add a task")
    print("2. Show tasks")
    print("3. Mark a task completed")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        task = input("Enter your task: ")
        
        tasks.append(task)
        number += 1
        print("Task added.")

    elif choice == "2":
        if number == 0:
            print("You have no tasks yet.")
        else:
            print("Your tasks:")
            for i in range(number):
                print(i + 1 , tasks[i])

    elif choice == "3":
        if number == 0:
            print("You have no tasks to mark as completed.")
        else:
            n=int(input("Enter the task number to mark as completed: "))
            if 1 <= n <= number:
                tasks.pop(n - 1)
                number -= 1
                print("Task marked as completed.")
            else:
                print("Invalid task number.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Please choose 1, 2, 3, or 4.")
