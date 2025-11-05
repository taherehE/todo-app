#!/usr/bin/env python3
"""
Simple TODO List App
Usage: python todo.py [add|list|done|delete] [task_id or description]
"""

import sys
import json
import os

TODO_FILE = 'todos.json'

def load_todos():
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, 'r') as f:
            return json.load(f)
    return []

def save_todos(todos):
    with open(TODO_FILE, 'w') as f:
        json.dump(todos, f, indent=2)

def add_task(description):
    todos = load_todos()
    task = {'id': len(todos) + 1, 'description': description, 'done': False}
    todos.append(task)
    save_todos(todos)
    print(f"Task added: {description}")

def list_tasks():
    todos = load_todos()
    if not todos:
        print("No tasks yet!")
        return
    for task in todos:
        status = "✓" if task['done'] else "○"
        print(f"{status} {task['id']}: {task['description']}")

def done_task(task_id):
    todos = load_todos()
    for task in todos:
        if task['id'] == task_id:
            task['done'] = True
            save_todos(todos)
            print(f"Task {task_id} marked as done!")
            return
    print(f"Task {task_id} not found.")

def delete_task(task_id):
    todos = load_todos()
    todos = [t for t in todos if t['id'] != task_id]
    save_todos(todos)
    print(f"Task {task_id} deleted!")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python todo.py [add|list|done|delete] [args]")
        sys.exit(1)
    
    cmd = sys.argv[1]
    if cmd == 'add' and len(sys.argv) > 2:
        add_task(' '.join(sys.argv[2:]))
    elif cmd == 'list':
        list_tasks()
    elif cmd == 'done' and len(sys.argv) > 2:
        done_task(int(sys.argv[2]))
    elif cmd == 'delete' and len(sys.argv) > 2:
        delete_task(int(sys.argv[2]))
    else:
        print("Invalid command!")