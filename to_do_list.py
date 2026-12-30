tasks = []

while True:
    print("\n==== MY TO-DO-LIST====")
    print("1. Add Task")
    print("2. View Task")
    print("3. Delete Task")
    print("4. Exit")

    choice=input("enter your choice")

    if choice=="1":
        task=input("enter your task:")
        tasks.append(task)
        print("task added successfully")

    elif choice=="2":
        if len(tasks)==0:
            print("No tasks available")  
        else:
            print("\nYour Tasks:")
            for i,task in enumerate(tasks,start=1):
                print(i,task)

    elif choice=="3":
        if len(tasks)==0:
            print("No task to delete!")
        else:
            for i, task in enumerate(tasks,start=1):
                print(i,task)

            task_no=int(input("enter task number to delete:"))

            if 1<=task_no<=len(tasks):
                removed=tasks.pop(task_no-1) 
                print(removed,"deleted successfully!")
            else:
                print("Invalid task unmber!")
    elif choice=="4":
        print("thank you for using To-Do List!")
        break
    else:
        print("Invalid choice! Try again")                       
                  