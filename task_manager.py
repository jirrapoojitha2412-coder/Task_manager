"""Task & Study Manager - beginner-friendly CLI app (works in Pydroid 3).
Tasks are saved in tasks.json in the current folder."""
import json
# ---------- Settings ----------
FILE_NAME = "tasks.json"
PRIORITIES = ("high", "medium", "low")

# ---------- Task class: represents ONE task ----------
class Task:
    def __init__(self, title, priority, done=False):
        self.title = title
        self.priority = priority
        self.done = done

    def to_dict(self):
        return {"title": self.title, "priority": self.priority, "done": self.done}

    def __str__(self):
        mark = "[✓]" if self.done else "[ ]"
        return f"{mark} {self.title} (priority: {self.priority})"

# ---------- TaskManager class: manages the LIST of tasks ----------
class TaskManager:
    def __init__(self):
        self.tasks = []
        self.load_tasks()

    # --- Saving and loading ---
    def load_tasks(self):
        try:
            with open(FILE_NAME, "r", encoding="utf-8") as f:
                self.tasks = [Task(**item) for item in json.load(f)]
        except FileNotFoundError:
            pass  # First run: no file yet, keep the empty list
        except (json.JSONDecodeError, TypeError):
            print("Could not read tasks.json - starting empty.")

    def save_tasks(self):
        try:
            with open(FILE_NAME, "w", encoding="utf-8") as f:
                json.dump([t.to_dict() for t in self.tasks], f, indent=2)
        except OSError as error:
            print(f"Error saving file: {error}")

    # --- Menu actions ---
    def add_task(self, title, priority):
        self.tasks.append(Task(title, priority))
        self.save_tasks()
        print(f"Added: {title}")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks yet. Add one!")
        for number, task in enumerate(self.tasks, start=1):
            print(f"{number}. {task}")

    def complete_task(self, number):
        if 1 <= number <= len(self.tasks):
            self.tasks[number - 1].done = True
            self.save_tasks()
            print(f"Completed: {self.tasks[number - 1].title}")
        else:
            print("No task with that number.")

    def delete_task(self, number):
        """Remove a task by its displayed number (1-based) and save right away."""
        try:
            if number < 1:  # Stop negative numbers from counting from the end
                raise IndexError
            removed = self.tasks.pop(number - 1)
        except IndexError:
            print("No task with that number.")
            return
        self.save_tasks()
        print(f"Deleted: {removed.title}")

    def high_priority_summary(self):
        pending = [t for t in self.tasks if t.priority == "high" and not t.done]
        print(f"Pending high-priority tasks: {len(pending)}")
        for task in pending:
            print(f"  - {task.title}")

# ---------- Input helper (with validation) ----------
def ask_text(prompt, allowed=None):
    """Keep asking until the answer is non-empty (and in 'allowed', if given)."""
    while True:
        answer = input(prompt).strip()
        if allowed is None and answer:
            return answer
        if allowed is not None and answer.lower() in allowed:
            return answer.lower()
        print("Invalid input, try again.")

# ---------- Main program ----------
def main():
    manager = TaskManager()
    while True:
        print("\n=== Task & Study Manager ===")
        print("1) Add Task\n2) View All Tasks\n3) Mark Task Complete")
        print("4) Pending High-Priority Summary\n5) Delete Task\n6) Quit")
        choice = input("Choose 1-6: ").strip()
        if choice == "1":
            manager.add_task(ask_text("Task title: "),
                             ask_text("Priority (high/medium/low): ", PRIORITIES))
        elif choice == "2":
            manager.view_tasks()
        elif choice == "3":
            manager.view_tasks()
            try:
                manager.complete_task(int(input("Task number: ")))
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "4":
            manager.high_priority_summary()
        elif choice == "5":
            manager.view_tasks()
            try:
                manager.delete_task(int(input("Task number to delete: ")))
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "6":
            print("Goodbye! Keep studying!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 6.")

if __name__ == "__main__":
    main()
