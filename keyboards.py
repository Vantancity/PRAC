from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.state import State, StatesGroup
class RegistrationState(StatesGroup):
    waiting_for_username = State()
    waiting_for_password = State()
    
class LoginState(StatesGroup):
    waiting_for_username = State()
    waiting_for_password = State()
    
class CreateTaskState(StatesGroup):
    waiting_for_title = State()
    waiting_for_description = State()
    waiting_for_category = State()
    waiting_for_priority = State()
    
enter = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Sign up", callback_data="signup")],    
    [InlineKeyboardButton(text="Sign in", callback_data="login")]
])
main_markap = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Создать задачу", callback_data="create_task")],
        [InlineKeyboardButton(text="Мои задачи", callback_data="get_all_tasks")],
        [
            InlineKeyboardButton(
                text="Поиск задачи по id", callback_data="find_task_by_id"
            )
        ],
        [InlineKeyboardButton(text="Удалить задачу", callback_data="delete_task")],
        [InlineKeyboardButton(text="Обновить задачу", callback_data="update_task")],
        [
            InlineKeyboardButton(
                text="Сортировать по приоритету", callback_data="sort_tasks_by_priority"
            )
        ],
        [InlineKeyboardButton(text="Сортировать по id", callback_data="sort_by_id")],
        [InlineKeyboardButton(text="Обновить статус", callback_data="update_status")],
    ]
)