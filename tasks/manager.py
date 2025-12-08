from tasks.task import Task
import json
import os
import utils.history as history

def load_tasks():
    if os.path.exists("data/tasks.json"):
        with open("data/tasks.json", "r", encoding="utf-8") as f:
            raw = json.load(f)
            task_objs = []
            for item in raw:
                task_obj = Task(
                    id=item["id"],
                    title=item["title"],
                    description=item["description"],
                    category=item["category"],
                    priority=item["priority"],
                    status=item["status"],
                    user_id=item["user_id"]
                )
                task_objs.append(task_obj)
        return task_objs
    else:
        return []


def save_tasks(tasks):
    list = []
    for task in tasks:
        list.append(task.to_dict())
    
    with open("data/tasks.json", "w", encoding="utf-8") as f:
        json.dump(list, f, ensure_ascii=False, indent=4)
        
def generate_id():
    tasks = load_tasks()
    if tasks:
        return max(task.id for task in tasks) + 1
    else:
        return 1
    
def create_task(title, description, category, priority, user_id):
    tasks = load_tasks()
    new_id = generate_id()
    new_task = Task(new_id, title, description, category, priority, user_id=user_id)
    tasks.append(new_task)
    save_tasks(tasks)
    
    event = {
        "action": "create",
        "task_id": new_task.id,
        "title": new_task.title
    }
    history.write_history(event)
    
    return new_task

def get_all_tasks(user_id):
    tasks = load_tasks()
    result = []
    for task in tasks:
        if task.user_id == user_id:
            result.append(task)
            
    return result

def find_task_by_id(task_id, user_id):
    tasks = load_tasks()
    for task in tasks:
        if task.id == task_id and task.user_id == user_id:
            return task
    return None


def delete_task(task_id, user_id):
    tasks = load_tasks()
    task_to_delete = None

    for task in tasks:
        if task.id == task_id:
            task_to_delete = task
            break

    if task_to_delete is None:
        return False

    if task_to_delete.user_id != user_id:
        return False

    new_tasks = [t for t in tasks if t.id != task_id]
    save_tasks(new_tasks)

    event = {
        "action": "delete",
        "task_id": task_id
    }
    history.write_history(event)

    return True

def update_task(task_id, new_data, user_id):
    tasks = load_tasks()
    found_task = None

    for task in tasks:
        if task.id == task_id:
            found_task = task
            break

    if found_task is None:
        return False

    if found_task.user_id != user_id:
        return False

    old_status = found_task.status
    old_title = found_task.title
    old_desc = found_task.description
    old_category = found_task.category
    old_priority = found_task.priority

    if "title" in new_data:
        new_title = new_data["title"]
        if new_title != old_title:
            found_task.title = new_title
            history.write_history({
                "action": "update",
                "task_id": task_id,
                "field": "title",
                "old": old_title,
                "new": new_title
            })

    if "description" in new_data:
        new_desc = new_data["description"]
        if new_desc != old_desc:
            found_task.description = new_desc
            history.write_history({
                "action": "update",
                "task_id": task_id,
                "field": "description",
                "old": old_desc,
                "new": new_desc
            })

    if "category" in new_data:
        new_cat = new_data["category"]
        if new_cat != old_category:
            found_task.category = new_cat
            history.write_history({
                "action": "update",
                "task_id": task_id,
                "field": "category",
                "old": old_category,
                "new": new_cat
            })

    if "priority" in new_data:
        new_pr = new_data["priority"]
        if new_pr != old_priority:
            found_task.priority = new_pr
            history.write_history({
                "action": "update",
                "task_id": task_id,
                "field": "priority",
                "old": old_priority,
                "new": new_pr
            })
            
    if "status" in new_data:
        new_status = new_data["status"]
        if new_status != old_status:
            found_task.status = new_status

            history.write_history({
                "action": "update",
                "task_id": task_id,
                "field": "status",
                "old": old_status,
                "new": new_status
            })

    save_tasks(tasks)
    return True

def sort_category(category, user_id):
    tasks = load_tasks()
    result = []
    
    for task in tasks:
        if task.category == category and task.user_id == user_id:
            result.append(task)
            
    return result

def sort_priority(priority, user_id):
    tasks = load_tasks()
    result = []
    
    for task in tasks:
        if task.priority == priority and task.user_id == user_id:
            result.append(task)
            
    return result

def sort_status(status, user_id):
    tasks = load_tasks()
    result = []
    
    for task in tasks:
        if task.status == status and task.user_id == user_id:
            result.append(task)
            
    return result

def sort_by_priority(user_id):
    tasks = load_tasks()
    user_tasks = [task for task in tasks if task.user_id == user_id]
    return sorted(user_tasks, key=lambda task: task.priority)

def sort_by_id(user_id):
    tasks = load_tasks()
    user_tasks = [task for task in tasks if task.user_id == user_id]
    return sorted(user_tasks, key=lambda task: task.id)

def update_status(task_id, new_status, user_id):
    new_data = {"status": new_status}
    return update_task(task_id, new_data, user_id)