import json
import os

FILEPATH = os.path.join(os.path.dirname(__file__), "tasks.json")


def load_tasks():
    if not os.path.exists(FILEPATH):
        return []
    with open(FILEPATH, "r", encoding="utf-8") as file:
        return json.load(file)


def save_tasks(tasks):
    with open(FILEPATH, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)


def check_text(text):
    text = text.strip()
    if not text:
        raise ValueError("Текст завдання не може бути порожнім")
    return text


def check_number(tasks, number):
    if number < 1 or number > len(tasks):
        raise ValueError(f"Немає завдання з номером {number}")


def add_task(tasks, text):
    tasks.append(check_text(text))
    save_tasks(tasks)


def edit_task(tasks, number, text):
    check_number(tasks, number)
    tasks[number - 1] = check_text(text)
    save_tasks(tasks)


def complete_task(tasks, number):
    check_number(tasks, number)
    done = tasks.pop(number - 1)
    save_tasks(tasks)
    return done


def clear_tasks(tasks):
    tasks.clear()
    save_tasks(tasks)
