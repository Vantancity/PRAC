from datetime import datetime

def log(message):
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{date}] {message}\n"

    with open("data/logs.txt", "a", encoding="utf-8") as file:
        file.write(line)
