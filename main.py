class Task:
    def __init__(self, title, description, deadline):
        self.title = title
        self.description = description
        self.deadline = deadline
        self.is_completed = False

class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, title, description, deadline):
        new_task = Task(title, description, deadline)
        self.tasks.append(new_task)

    def remove_task(self, title):
        for task in self.tasks:
            if task.title == title:
                self.tasks.remove(task)
                break

    def mark_as_done(self, title):
        for task in self.tasks:
            if task.title == title:
                task.is_completed = True
                break

    def show_tasks(self):
        print("Список завдань:")
        for task in self.tasks:
            status = "Виконано" if task.is_completed else "Не виконано"
            print(f"{task.title} | {task.deadline} | {status}")
            print(f"Опис: {task.description}")
            print("-" * 20)

manager = TaskManager()

manager.add_task("Математика", "Зробити номер 5", "Завтра")
manager.add_task("Прибирання", "Помити посуд", "Сьогодні")

manager.show_tasks()

manager.mark_as_done("Прибирання")
manager.remove_task("Математика")

print("\nПісля змін:")
manager.show_tasks()