# ISKALARSync - Student Task Manager

from datetime import datetime

tasks = []

def motivational_message():
    messages = [
        "Great job! Keep going!",
        "You're making progress, stay focused!",
        "Well done! One step closer to success!",
        "Keep it up! You're doing amazing!",
        "Nice work! Stay consistent!"
    ]
    import random
    return random.choice(messages)

def add_task():
    name = input("What is the task? ")

    subjects = [
        "Earth Science", "Algebra", "Geometry", "Biology", "VALED",
        "PEHM", "English", "Filipino", "ADTECH",
        "Social Science", "Computer Science", "Physics", "Chemistry"
    ]

    print("\nChoose subject:")
    for i, sub in enumerate(subjects, 1):
        print(f"{i}. {sub}")

    subject_choice = int(input("Enter subject number: ")) - 1
    subject = subjects[subject_choice]

    difficulty = int(input("How hard is it? (1 to 10): "))

    due_date = input("When is it due? (YYYY-MM-DD): ")
    due_date = datetime.strptime(due_date, "%Y-%m-%d")

    task = {
        "name": name,
        "subject": subject,
        "difficulty": difficulty,
        "due_date": due_date,
        "done": False
    }

    tasks.append(task)
    print("Task added!\n")

def view_tasks():
    if not tasks:
        print("No tasks available.\n")
        return

    # Sort by difficulty (desc) and due date (asc)
    sorted_tasks = sorted(tasks, key=lambda x: (-x["difficulty"], x["due_date"]))

    print("\nYour Tasks:")
    for i, task in enumerate(sorted_tasks, 1):
        status = "Done" if task["done"] else "Pending"
        due = task["due_date"].strftime("%Y-%m-%d")
        print(f"{i}. {task['name']} | {task['subject']} | Difficulty: {task['difficulty']} | Due: {due} | {status}")
    print()

def mark_done():
    view_tasks()
    if not tasks:
        return

    choice = int(input("Enter task number to mark as done: ")) - 1

    # Re-sort same way to match display
    sorted_tasks = sorted(tasks, key=lambda x: (-x["difficulty"], x["due_date"]))

    if 0 <= choice < len(sorted_tasks):
        sorted_tasks[choice]["done"] = True
        print("Task marked as done!")
        print(motivational_message(), "\n")
    else:
        print("Invalid choice.\n")

def main():
    while True:
        print("What do you want to do?")
        print("1 - Add a new task")
        print("2 - View all tasks")
        print("3 - Mark a task as done")
        print("4 - Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            mark_done()
        elif choice == "4":
            print("Goodbye! Stay productive!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()