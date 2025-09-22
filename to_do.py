# plans = []  # Store all plans here

def show_menu():
    while True:
        print("\nMy daily TO-DO LIST")
        print(" Mark a plan as done")
        print("1. Add a plan")
        print("2. View all plans")
        print("3. Mark a plan as done")
        print("4. Remove a plan")
        print("5. Quit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_plan()
        elif choice == "2":
            view_plans()
        elif choice == "3":
            mark_done()
        elif choice == "4":
            remove_plan()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

def add_plan():
    task = input("Enter your plan: ")
    plans.append({"task": task, "done": False})
    print(f"Plan added: {task}")
                                
def view_plans():
    if not plans:
        print("No plans yet.")
    else:
        for i, p in enumerate(plans, 1):
            status = "Done" if p["done"] else "NOT DONE"
            print(f" {p['task']} - {status}")

def mark_done():
    view_plans()
    if plans:
        try:
            num = int(input("Enter the number of the plan to mark as done: "))
            if 1 <= num <= len(plans):
                plans[num-1]["done"] = True
                print(f"Plan '{plans[num-1]['task']}' marked as done.")
            else:
                print("Invalid number.")
        except ValueError:
            print("Please enter a valid number.")

def remove_plan():
    view_plans()
    if plans:
        try:
            num = int(input("Enter the number of the plan to remove: "))
            if 1 <= num <= len(plans):
                removed = plans.pop(num-1)
                print(f"Removed plan: {removed['task']}")
            else:
                print("Invalid number.")
        except ValueError:
            print("Please enter a valid number.")

show_menu()
