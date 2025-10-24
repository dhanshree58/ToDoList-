
import json
import os
from typing import List, Dict, Optional


# Lazy Firebase initialization with local JSON fallback
_db = None


def get_db():
    """Return a Firestore client or None if credentials are missing."""
    global _db
    if _db is not None:
        return _db
    try:
        # import inside function to avoid import-time failure when credentials are missing
        from firebase_setup import initialize_firebase
        _db = initialize_firebase()
        return _db
    except FileNotFoundError:
        _db = None
        return None


LOCAL_TASKS_FILE = os.path.join(os.path.dirname(__file__), "local_tasks.json")


class Todo:
    def __init__(self, name, description, timing):
        self.name = name
        self.description = description
        self.timing = timing

    def __str__(self):
        return f"{self.name} {self.description} {self.timing}"

    def __repr__(self):
        return self.__str__()

def add_task_to_firebase(task: Todo):
    """Add task to Firestore if available, otherwise save to local JSON file."""
    data = {'name': task.name, 'description': task.description, 'timing': task.timing}
    db = get_db()
    if db:
        db.collection("tasks").add(data)
    else:
        # fallback: append to local JSON
        tasks = load_local_tasks()
        tasks.append(data)
        save_local_tasks(tasks)

def get_all_tasks_from_firebase():
    """Fetch tasks from Firestore when available, otherwise from local JSON.

    Returns a list of `Todo` instances.
    """
    db = get_db()
    tasks: List[Todo] = []
    if db:
        docs = db.collection("tasks").stream()
        for doc in docs:
            task_data = doc.to_dict()
            task = Todo(task_data.get('name', ''), task_data.get('description', ''), task_data.get('timing', ''))
            tasks.append(task)
        return tasks

    # local fallback
    data_list = load_local_tasks()
    for td in data_list:
        task = Todo(td.get('name', ''), td.get('description', ''), td.get('timing', ''))
        tasks.append(task)
    return tasks

def clear_all_tasks_in_firebase():
    """Clear tasks from Firestore if available, otherwise clear local JSON file."""
    db = get_db()
    if db:
        docs = db.collection("tasks").stream()
        for doc in docs:
            db.collection("tasks").document(doc.id).delete()
    else:
        # clear local fallback
        save_local_tasks([])


def load_local_tasks() -> List[Dict]:
    try:
        if os.path.exists(LOCAL_TASKS_FILE):
            with open(LOCAL_TASKS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
    except Exception:
        pass
    return []


def save_local_tasks(tasks: List[Dict]):
    try:
        with open(LOCAL_TASKS_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=2)
    except Exception:
        pass


if __name__ == '__main__':
    # This file defines the Todo model and Firebase helper functions.
    # The Kivy UI is in `main.py`. Running this module directly won't start the app.
    print("This module contains the Todo model and Firebase helpers. Run 'python main.py' to start the Kivy UI.")
