task = []

while True:
    print("------------Welcome to the Deniz Task Manager!------------")
    choice = int(input("Enter [1] to add a task, [2] to view tasks, [3] to delete a task, or [4] to exit: ")) 
    if choice == 1:
        task_name = input("Enter the task name: ")
        task.append(task_name)
        print(f"Task '{task_name}' added successfully!")
    elif choice == 2: 
        if not task:
            print("No tasks available.")
        else: 
            print("Here are your current tasks:")
            print(task)
    elif choice == 3:
        if not task:
            print("No tasks available to delete.")
        else: 
            print("Which task would you like to delete? Here are your current tasks:")
            print(task)
            task_to_delete = input("Enter the task name to delete: ")
            task.remove(task_to_delete)
            print("Task deleted successfully!")
            
    elif choice == 4:
        print("exiting the Task Manager. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 4.")
        if choice == str:
            print("Please enter a valid number.")
           

            