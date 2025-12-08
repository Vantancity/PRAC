import hashlib
from storage.db import load_users, save_users


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def generate_user_id(users):
    if not users:
        return 1
    return max(u["id"] for u in users) + 1


def user_exists(username):
    users = load_users()
    return any(u["username"] == username for u in users)


def register(username, password):
    users = load_users()

    # Проверка: пользователь существует?
    if any(u["username"] == username for u in users):
        return False, "Пользователь уже существует"

    hashed = hash_password(password)

    # Генерируем ID
    new_id = generate_user_id(users)

    new_user = {
        "id": new_id,
        "username": username,
        "password": hashed,
        "role": "user"   # пока всегда user
    }

    users.append(new_user)
    save_users(users)

    return True, "Регистрация успешна"


def login(username, password):
    users = load_users()
    hashed = hash_password(password)

    for user in users:
        if user["username"] == username and user["password"] == hashed:
            return True, "Вход выполнен успешно", user["id"]

    return False, "Неверный логин или пароль", None
