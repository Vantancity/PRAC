from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from auth.users import register, login
from tasks.manager import create_task, get_all_tasks, find_task_by_id, delete_task, update_task, sort_by_priority, sort_by_id, update_status
from tasks.task import Task
import asyncio
from keyboards import (
    RegistrationState, LoginState, CreateTaskState, 
    enter, main_markap
)

BOT_TOKEN = "8307100666:AAEjYNYR-Zg-j6QK5_JOtHbSsuSUMhf1ehI"

bot = Bot(token=BOT_TOKEN)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)

@dp.message(Command("start"))
async def start_command_handler(message: types.Message):
    await message.answer(
        text="Добро пожаловать! Пожалуйста, выберите действие:",
        reply_markup=enter
    ) 
    
@dp.callback_query(F.data == "signup")
async def signup_callback_handler(callback_query: types.CallbackQuery, state: FSMContext):
    await callback_query.answer()
    await callback_query.message.answer("Регистрация начата.")
    await callback_query.message.answer("Введите имя пользователя:")
    await state.set_state(RegistrationState.waiting_for_username)
    
@dp.message(RegistrationState.waiting_for_username)
async def process_reg_username(message: types.Message, state: FSMContext):
    await state.update_data(username=message.text)
    await message.answer("Введите пароль:")
    await state.set_state(RegistrationState.waiting_for_password)
    
@dp.message(RegistrationState.waiting_for_password)
async def process_reg_password(message: types.Message, state: FSMContext):
    user_data = await state.get_data()
    username = user_data['username']
    password = message.text
    await state.clear()
    
    register(username, password)
    await message.answer("Регистрация завершена!")
    
@dp.callback_query(F.data == "login")
async def login_callback_handler(callback_query: types.CallbackQuery, state: FSMContext):
    try:
        await callback_query.answer()
        await callback_query.message.answer("Авторизация начата.")
        await callback_query.message.answer("Введите имя пользователя:")
        await state.set_state(LoginState.waiting_for_username)
    except Exception as e:
        print(f"Error in login callback: {e}")
    
@dp.message(LoginState.waiting_for_username)
async def process_login_username(message: types.Message, state: FSMContext):
    await state.update_data(username=message.text)
    await message.answer("Введите пароль:")
    await state.set_state(LoginState.waiting_for_password)
    
@dp.message(LoginState.waiting_for_password)
async def process_login_password(message: types.Message, state: FSMContext):
    user_data = await state.get_data()
    username = user_data['username']
    password = message.text
    await state.clear()
    
    login(username, password)
    await message.answer("Авторизация завершена!")
    await message.answer("Теперь вы можете использовать бота.", reply_markup=main_markap)
    
@dp.callback_query(F.data == "create_task")
async def create_task_callback_handler(callback_query: types.CallbackQuery, state: FSMContext):
    await callback_query.answer()
    await callback_query.message.answer("Создание задачи начато.")
    await callback_query.message.answer("Введите название задачи:")
    await state.set_state(CreateTaskState.waiting_for_title)
    
@dp.message(CreateTaskState.waiting_for_title)
async def process_task_title(message: types.Message, state: FSMContext):
    await state.update_data(title=message.text)
    await message.answer("Введите описание задачи:")
    await state.set_state(CreateTaskState.waiting_for_description)
@dp.message(CreateTaskState.waiting_for_description)
async def process_task_description(message: types.Message, state: FSMContext):
    await state.update_data(description=message.text)
    await message.answer("Введите категорию задачи:")
    await state.set_state(CreateTaskState.waiting_for_category)
    
@dp.message(CreateTaskState.waiting_for_category)
async def process_task_category(message: types.Message, state: FSMContext):
    await state.update_data(category=message.text)
    await message.answer("Введите приоритет задачи (число):")
    await state.set_state(CreateTaskState.waiting_for_priority)
    
@dp.message(CreateTaskState.waiting_for_priority)
async def process_task_priority(message: types.Message, state: FSMContext):
    user_data = await state.get_data()
    title = user_data['title']
    description = user_data['description']
    category = user_data['category']
    priority = int(message.text)
    await state.clear()
    
    create_task(title, description, category, priority, message.from_user.id)  
    await message.answer("Задача создана!")
    
@dp.callback_query(F.data == "get_all_tasks")
async def get_tasks(callback_query: types.CallbackQuery):
    tasks = get_all_tasks(callback_query.from_user.id)
    if not tasks:
        await callback_query.message.answer("У вас нет задач.")
        return
    
    tasks_text = "\n".join([f"ID: {task.id}, Название: {task.title}, Статус: {task.status}, Пририотет: {task.priority}" for task in tasks])
    await callback_query.message.answer(f"Ваши задачи:\n{tasks_text}")
    
@dp.callback_query(F.data == "find_task_by_id")    
async def find_task_by_id_callback_handler(callback_query: types.CallbackQuery, state: FSMContext):
    await callback_query.answer()
    await callback_query.message.answer("Введите ID задачи, которую хотите найти:")
    await state.set_state("waiting_for_task_id")
    
@dp.message(state="waiting_for_task_id")
async def process_find_task_by_id(message: types.Message, state: FSMContext):
    task_id = int(message.text)
    await state.clear()
    
    task = find_task_by_id(task_id, message.from_user.id)
    if task:
        await message.answer(f"Задача найдена:\nID: {task.id}, Название: {task.title}, Описание: {task.description}, Статус: {task.status}, Приоритет: {task.priority}")
    else:
        await message.answer("Задача с таким ID не найдена.")

@dp.callback_query(F.data == "delete_task")
async def delete_task_callback_handler(callback_query: types.CallbackQuery, state: FSMContext):
    await callback_query.answer()
    await callback_query.message.answer("Введите ID задачи, которую хотите удалить:")
    await state.set_state("waiting_for_delete_task_id")
    
@dp.message(state="waiting_for_delete_task_id")
async def process_delete_task_by_id(message: types.Message, state: FSMContext):
    task_id = int(message.text)
    await state.clear()
    
    success = delete_task(task_id, message.from_user.id)
    if success:
        await message.answer("Задача успешно удалена.")
    else:
        await message.answer("Задача с таким ID не найдена.")
        
@dp.callback_query(F.data == "update_task")
async def update_task_callback_handler(callback_query: types.CallbackQuery, state: FSMContext):
    await callback_query.answer()
    await callback_query.message.answer("Введите ID задачи, которую хотите обновить:")
    await state.set_state("waiting_for_update_task_id")
    
@dp.message(state="waiting_for_update_task_id")
async def process_update_task_by_id(message: types.Message, state: FSMContext):
    task_id = int(message.text)
    await state.update_data(task_id=task_id)
    await message.answer("Введите новое название задачи:")
    await state.set_state("waiting_for_update_task_title")
    
@dp.message(state="waiting_for_update_task_title")
async def process_update_task_title(message: types.Message, state: FSMContext): 
    user_data = await state.get_data()
    task_id = user_data['task_id']
    new_title = message.text
    await state.update_data(new_title=new_title)
    await message.answer("Введите новое описание задачи:")
    await state.set_state("waiting_for_update_task_description")
    
@dp.message(state="waiting_for_update_task_description")
async def process_update_task_description(message: types.Message, state: FSMContext):
    user_data = await state.get_data()
    task_id = user_data['task_id']
    new_title = user_data['new_title']
    new_description = message.text
    await state.clear()
    
    success = update_task(task_id, new_title, new_description, message.from_user.id)
    if success:
        await message.answer("Задача успешно обновлена.")
    else:
        await message.answer("Задача с таким ID не найдена.")
        
@dp.callback_query(F.data == "sort_tasks_by_priority")
async def sort_tasks_by_priority_callback_handler(callback_query: types.CallbackQuery):
    await callback_query.answer()
    tasks = sort_by_priority(callback_query.from_user.id)
    if not tasks:
        await callback_query.message.answer("У вас нет задач.")
        return
    
    tasks_text = "\n".join([f"ID: {task.id}, Название: {task.title}, Приоритет: {task.priority}" for task in tasks])
    await callback_query.message.answer(f"Задачи, отсортированные по приоритету:\n{tasks_text}")
    
@dp.callback_query(F.data == "sort_by_id")
async def sort_tasks_by_id_callback_handler(callback_query: types.CallbackQuery):
    await callback_query.answer()
    tasks = sort_by_id(callback_query.from_user.id)
    if not tasks:
        await callback_query.message.answer("У вас нет задач.")
        return
    
    tasks_text = "\n".join([f"ID: {task.id}, Название: {task.title}" for task in tasks])
    await callback_query.message.answer(f"Задачи, отсортированные по ID:\n{tasks_text}")
    
@dp.callback_query(F.data == "update_status")
async def update_status_callback_handler(callback_query: types.CallbackQuery, state: FSMContext):
    await callback_query.answer()
    await callback_query.message.answer("Введите ID задачи, статус которой хотите обновить:")
    await state.set_state("waiting_for_status_task_id")
    
@dp.message(state="waiting_for_status_task_id")
async def process_update_status_task_id(message: types.Message, state: FSMContext):
    task_id = int(message.text)
    await state.update_data(task_id=task_id)
    await message.answer("Введите новый статус задачи:")
    await state.set_state("waiting_for_new_status")
    
@dp.message(state="waiting_for_new_status")
async def process_update_status_new_status(message: types.Message, state: FSMContext):
    user_data = await state.get_data()
    task_id = user_data['task_id']
    new_status = message.text
    await state.clear()
    
    success = update_status(task_id, new_status, message.from_user.id)
    if success:
        await message.answer("Статус задачи успешно обновлен.")
    else:
        await message.answer("Задача с таким ID не найдена.")

async def main():
    await dp.start_polling(bot)
    
if __name__ == '__main__':
    asyncio.run(main())