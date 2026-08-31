import os
from datetime import datetime

def reg_user():
    new_username = input("Enter new username: ") # Enter new username and password.
    new_password = input("Enter new password: ")
    password_confirmation = input("Enter new password again for confirmation: ")

    with open("user.txt", "r") as file:
        for line in file:
            tasks = line.strip().split(", ")
            if new_username == tasks[0]: # Checks if username already exists, if it does error message pops up.
                 print("Username already exists. Please pick another name.")
            elif new_password == password_confirmation: # Checks if passwords matches.
                with open("user.txt", "a") as file: # Adds new user to user.txt.
                    file.write(f"\n{new_username}, {new_password}")
                    print(f"{new_username} has been registered successfully.")
            else:
                print("Passwords did not match therefore user has not been registered.")

def add_task():
    assigned_to = input("Enter the username to whom the task is assigned to: ").strip() 
    task_title = input("Enter the title of the task: ").strip() 
    descript_task = input("Enter the description of the task: ").strip() 
    
    today_date = datetime.today()
    current_date = today_date.strftime('%d %b %Y')
    
    due_date_str = input("Enter the due date of task (dd Mmm yyyy): ").capitalize().strip() 
    due_date = datetime.strptime(due_date_str, '%d %b %Y').date() 
    
    is_complete = "No"

    with open("tasks.txt", "a") as file:
        file.write(f"\n{assigned_to}, {task_title}, {descript_task}, {current_date}, {due_date.strftime('%d %b %Y')}, {is_complete}")
        print(f"{task_title} has been successfully added.")

def view_all():
    with open("tasks.txt", "r") as file: # Reads all from tasks.txt. 
        for i, line in enumerate(file):
            tasks_info = line.strip().split(", ")

            if len(tasks_info) >= 6: # Displays all the tasks in tasks.txt.
                print("\n" + str(i + 1) + "." "Task: {}  \n Assigned to: {} \n Date assigned: {}"
                      "\n Due date: {} \n Completion: {} \n Description: {}".format(
                    tasks_info[1], tasks_info[0], tasks_info[3], tasks_info[4], tasks_info[5], tasks_info[2]))
            else:
                print(f"\n{i + 1}. Incomplete task information. Skipping...")

def view_mine():
    name = input("Enter your username: ")
    tasks = []
    user_tasks_count = {} 

    with open("tasks.txt", "r") as file: # Reads all tasks from tasks.txt.
        line_number = 1

        for i, line in enumerate(file, start=1): # Adds a corresponding numbers to tasks.
            tasks_info = line.strip().split(",")

            if len(tasks_info) >= 6: 
                if name == tasks_info[0] and (name == username or username == "admin"): # Prints out tasks for the specific user.
                    user_tasks_count.setdefault(tasks_info[0], 0)  
                    user_tasks_count[tasks_info[0]] += 1  
                    task_number = user_tasks_count[tasks_info[0]]
                    print("\n" + str(task_number) + "." "Task: {} \n Assigned to: {} \n Date assigned: {}"
                          "\n Due date: {} \n Completion: {} \n Description: {}".format(
                        tasks_info[1], tasks_info[0], tasks_info[3], tasks_info[4], tasks_info[5], tasks_info[2]))
                    tasks.append(tasks_info)

                line_number += 1

            if username != name and tasks_info[0] != name: # Doesn't allow user to view other users tasks.
                print(f"You do not have permission to look at {name}'s tasks.")
                break

    if not tasks:
        print(f"No tasks found for {name}")
        return

    select_task_number = input("\nEnter the number of the task you want to edit (-1 to return to the main menu): ") # User can choose to edit task by picking task number.

    if select_task_number == "-1": # If user doesn't want to edit task can enter -1 to get back to main menu.
        return

    try:
        select_task_number = int(select_task_number)
        if 1 <= select_task_number <= len(tasks): # When the user chooses a task number this menu will appear and the option available he can edit.
            selected_task = tasks[select_task_number - 1]
            print("\nEditing Task:")
            print(f"Assigned to: {selected_task[0]}")
            print(f"Due date: {selected_task[4]}")
            print(f"Completion: {selected_task[5]}")

            new_assigned_to = input("Enter the name of the new user: ")
            new_due_date = input("Enter the new due date (dd Mmm yyyy): ") 
            new_completion = input("Enter yes or no if the task is completed: ").capitalize() 

            with open("tasks.txt", "r") as file: # Read all tasks from tasks.txt.
                all_tasks = [line.strip().split(",") for line in file]

            task_index = -1 # Find the index of the selected task
            for i, task_info in enumerate(all_tasks):
                if task_info[0] == selected_task[0] and task_info[1] == selected_task[1] and task_info[2] == selected_task[2]:
                    task_index = i
                    break

            if task_index != -1: # Update the specific task in the list
                all_tasks[task_index][0] = new_assigned_to
                all_tasks[task_index][4] = new_due_date
                all_tasks[task_index][5] = new_completion

                with open("tasks.txt", "w") as file: # Write all tasks back to the file
                    for task_info in all_tasks:
                        file.write(", ".join(map(str.strip, task_info)) + "\n")

                print(f"Task number {select_task_number} editing completed.")
            else:
                print("Task not found. Editing failed.")
        else:
            print("Invalid input. Please enter a valid task number.")
    except ValueError:
        print("Invalid input. Please enter a valid task number.")

def generate_reports():
    today_date = datetime.today() 
    current_date = today_date.date() 
    total_tasks = 0
    total_completed_tasks = 0
    total_uncompleted_tasks = 0
    total_overdue_tasks = 0
    overdue_tasks = 0

    with open("tasks.txt", "r") as file:  # Reads all tasks from tasks.txt.
        for line in file:
            tasks_info = line.strip().split(",")
            if len(tasks_info) >= 6:
                total_tasks += 1

                if tasks_info[5].lower() == "yes":  # Checks all tasks if any of them have a 'Yes'.
                    total_completed_tasks += 1  # If they do then they'll get added up.
                else:
                    total_uncompleted_tasks += 1  # If they don't have a 'Yes' the number gets added up.

                due_date_str = tasks_info[4].strip()
                if due_date_str:
                    try:
                        # Updated date format to match the actual format in tasks.txt
                        due_date = datetime.strptime(due_date_str, '%d %b %Y')
                        if due_date.date() < current_date:  # Compares due_date and current_date
                            total_overdue_tasks += 1
                    except ValueError as e:
                        print(f"Error parsing due date for task: {tasks_info}. Error: {e}")

    # Calculate percentages:
    percentage_uncompleted = (total_uncompleted_tasks / total_tasks) * 100 if total_tasks > 0 else 0
    percentage_overdue = (total_overdue_tasks / total_tasks) * 100 if total_tasks > 0 else 0

    # Writing task overview to txt file:
    with open("task_overview.txt", "w") as file:
        file.write("Task Overview: ")
        file.write(f"\nTotal number of tasks: {total_tasks}")
        file.write(f"\nTotal number of completed tasks: {total_completed_tasks}")
        file.write(f"\nTotal number of uncompleted tasks: {total_uncompleted_tasks}")
        file.write(f"\nTotal number of overdue tasks: {total_overdue_tasks}")
        file.write(f"\nPercentage of uncompleted tasks: {percentage_uncompleted:.2f}%")
        file.write(f"\nPercentage of overdue tasks: {percentage_overdue:.2f}%")

        # Open both user.txt and tasks.txt in read mode:
        with open("user.txt", "r") as user_file, open("tasks.txt", "r") as tasks_file:
            users = [line.strip().split(", ") for line in user_file]
            tasks = [line.strip().split(", ") for line in tasks_file if len(line.strip().split(", ")) >= 6]

            with open("user_overview.txt", "w") as overview_file:
                overview_file.write(f"Total number of users registered with task_manager.py: {len(users)}\n\n")

                for user in users:
                    username = user[0]
                    assigned_tasks = [task for task in tasks if task[0] == username]
                    total_assigned_tasks = len(assigned_tasks)
                    completed_tasks = [task for task in assigned_tasks if task[5].lower() == "yes"]
                    total_completed_tasks = len(completed_tasks)
                    percentage_completed = (total_completed_tasks / total_assigned_tasks) * 100 if total_assigned_tasks > 0 else 0
                    uncompleted_tasks = total_assigned_tasks - total_completed_tasks

                    for task in assigned_tasks:
                        try:
                            due_date = datetime.strptime(task[4], '%d %b %Y')
                            if due_date.date() < today_date.date():
                                overdue_tasks += 1
                        except ValueError as e:
                            print(f"Error parsing due date for user '{username}', task: {task}. Error: {e}")

                    # Writing user-specific information
                    overview_file.write(f"User: {username}\n")
                    overview_file.write(f"Total number of tasks assigned: {total_assigned_tasks}\n")
                    overview_file.write(f"Percentage of tasks completed: {percentage_completed:.2f}%\n")
                    overview_file.write(f"Total number of uncompleted tasks: {uncompleted_tasks}\n")
                    overview_file.write(f"Percentage of tasks assigned and not yet completed: {(uncompleted_tasks / total_assigned_tasks) * 100:.2f}%\n")
                    overview_file.write(f"Percentage of tasks assigned and completed: {percentage_completed:.2f}%\n")
                    overview_file.write(f"Percentage of tasks assigned and not completed: {(uncompleted_tasks / total_assigned_tasks) * 100:.2f}%\n")
                    overview_file.write(f"Percentage of tasks assigned and not completed that are overdue: {(overdue_tasks / uncompleted_tasks) * 100:.2f}%\n\n")

    print("Reports generated successfully.")
# Authentication loop
username = ""
password = ""         
login_successful = False 

while not login_successful:
    username = input("Enter username: ")
    password = input("Enter password: ")

    with open("user.txt", "r") as file:
        for line in file:
            tasks = line.strip().split(", ")

            if username == tasks[0] and password == tasks[1]:
                print("Welcome, {}".format(username))
                login_successful = True
                break

    if not login_successful:
        print("Login information incorrect. Please try again.")

while True:

    if username == "admin":
            menu = input('''\nSelect one of the following options:
r - register a user
a - add task
va - view all tasks
vm - view my tasks
gr - generate reports
ds - display statistics
e - exit
: ''').lower()
        
    elif username != "admin":
         menu = input('''\nSelect one of the following options:
r - register a user
a - add task
va - view all tasks
vm - view my tasks
e - exit
: ''').lower()
         
    if menu == "r" and username == "admin":
        reg_user()
   
    elif menu == "a":
        add_task()

    elif menu == "va":
            view_all()

    elif menu == "vm":
        view_mine()
        
    elif menu == "gr" and username == "admin":
        generate_reports()

    elif menu == 'ds' and username == "admin":
        # Check if task_overview.txt and user_overview.txt files exist
        task_overview_exists = os.path.exists("task_overview.txt")
        user_overview_exists = os.path.exists("user_overview.txt")

        if not task_overview_exists or not user_overview_exists:
            print("Reports not found. Generating reports...")
            generate_reports()

        # Read and display the contents of task_overview.txt
        with open("task_overview.txt", "r") as task_file:
            task_overview = task_file.read()
            print("\nTask Overview:")
            print(task_overview)

        # Read and display the contents of user_overview.txt
        with open("user_overview.txt", "r") as user_file:
            user_overview = user_file.read()
            print("\nUser Overview:")
            print(user_overview)

        try:
            for task in tasks:
                try:
            # Check if the due date is in the correct format
                    if len(task) >= 6 and task[5].strip().lower() == 'yes':
                        due_date = datetime.strptime(task[4], '%d %b %Y')
                except ValueError as e:
                    username = task[0]
                    print(f"Error parsing due date for user '{username}', task: {task}. Error: {e}")

        except ValueError as e:
            print(f"Error parsing due date. Error: {e}")

    elif menu == "e":
        print("Goodbye!!!")
        exit()

    else:
        print("You have made entered an invalid input. Please try again.")