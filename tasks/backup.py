import os
import json
from datetime import datetime
import utils.history as history


# -----------------------------
# BACKUP
# -----------------------------
def backup_tasks():
    # 1. Папка для бэкапов
    if not os.path.exists("data/backups"):
        os.makedirs("data/backups")

    # 2. Читаем tasks.json
    with open("data/tasks.json", "r", encoding="utf-8") as source_file:
        data = source_file.read()

    # 3. Имя файла
    date = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    backup_filename = f"tasks_backup_{date}.json"
    backup_path = os.path.join("data/backups", backup_filename)

    # 4. Записываем копию
    with open(backup_path, "w", encoding="utf-8") as backup_file:
        backup_file.write(data)

    # 5. История
    event = {
        "action": "backup",
        "file": backup_path
    }
    history.write_history(event)

    return backup_path


# -----------------------------
# EXPORT
# -----------------------------
def export_tasks(filename):
    # 1. Папка экспорта
    if not os.path.exists("data/exports"):
        os.makedirs("data/exports")

    # 2. Читаем задачи
    with open("data/tasks.json", "r", encoding="utf-8") as source_file:
        data = source_file.read()

    # 3. Имя файла
    if not filename.endswith(".json"):
        filename += ".json"

    export_path = os.path.join("data/exports", filename)

    # 4. Записываем файл
    with open(export_path, "w", encoding="utf-8") as export_file:
        export_file.write(data)

    # 5. История
    event = {
        "action": "export",
        "file": export_path
    }
    history.write_history(event)

    return export_path


# -----------------------------
# IMPORT
# -----------------------------
def import_tasks(filename):
    import_path = os.path.join("data/exports", filename)

    # 1. Проверяем файл
    if not os.path.exists(import_path):
        return False

    # 2. Читаем импортированный файл
    with open(import_path, "r", encoding="utf-8") as import_file:
        try:
            data = json.load(import_file)
        except:
            return False

    # 3. Проверяем, что data — список
    if not isinstance(data, list):
        return False

    # 4. Записываем в tasks.json
    with open("data/tasks.json", "w", encoding="utf-8") as tasks_file:
        json.dump(data, tasks_file, ensure_ascii=False, indent=4)

    # 5. История
    event = {
        "action": "import",
        "file": import_path
    }
    history.write_history(event)

    return True
# ВСЁ ИИ