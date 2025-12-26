
todo_list=[]


# funn for add
def add_task():
    task= input("Enter the task:")
    todo_list.append({ "Task":task , "Status":"pending"})
    print("Task added successfully \n")


# fuun for view all tasks
def view_task():
    print( "Your to do list")
    if len(todo_list) == 0 :
        print("No tasks are pending")
    else:
        for index, task in enumerate(todo_list,1):

         print(f"{index}: {task ['Task']}-{task ['Status']}")
    print("\n")          


# fun for  remove task
def remove_task():
    try:
            
        if todo_list == 0:
            print(" list is  empaty")
        else:
            search_index= int(input("Enter the no you want to remove"))-1
            if 0 <= search_index <= len(todo_list):
                removed_task= todo_list.pop(search_index)
                print(f"Task Removed : {removed_task}")
            else:
                print("Invalid task no ")
    except ValueError:
        print("Enter the valid  input")


# fun for mark done
def mark_done() :
    try:
            
        if todo_list == 0:
            print(" list is  empaty")
        else:
            search_index= int(input("Enter the no you want to mark as done"))-1
            if 0 <= search_index <= len(todo_list):
                todo_list[search_index]['status'] = 'done'

            else:
                print("Invalid task no input")
    except ValueError:
        print("Enter the valid  task no")

                       


# func for menu

def menu():
    while(True):
        print("**Main Menu**")
        print("1. Add a new task")
        print("2. View all tasks")
        print("3. Remove the task")
        print("4.Mark as completed")
        print("Exit")

        choice= input("Enter your choice: ")

        if choice == "1":
            add_task()

        elif choice == "2":
            view_task()

        elif choice == "3":
            remove_task()

        elif choice == "4":
            mark_done()

        elif choice == "5":
            print("Exiting the application")
            exit()
        else:
            print("Invalid input")
menu()                        
        
