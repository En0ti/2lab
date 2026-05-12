tasks = []

def add_task(title):
    if not title.strip():
        return "Ошибка: Пустое название!"
    tasks.append({"title": title, "completed": False})
    return f"Задача '{title}' добавлена."

def list_tasks():
    return tasks

if __name__ == "__main__":
    print(add_task("Сдать лабу"))
    print(list_tasks())