from datetime import datetime
import json
from utils.logger import log


def load_history():
    try:
        with open("data/history.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except:
        return []


def save_history(events):
    with open("data/history.json", "w", encoding="utf-8") as file:
        json.dump(events, file, indent=4, ensure_ascii=False)


def write_history(event):
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    event["time"] = time

    history = load_history()
    history.append(event)

    save_history(history)

    log(f"HISTORY: {event}")
