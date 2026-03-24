import config
import logging
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import ReplyKeyboardRemove, \
    ReplyKeyboardMarkup, KeyboardButton, \
    InlineKeyboardMarkup, InlineKeyboardButton
from base import SQL  # подключение класса SQL из файла base

db = SQL('db.db')  # соединение с БД

bot = Bot(token=config.TOKEN)
dp = Dispatcher()

logging.basicConfig(level=logging.INFO)

#inline клавиатура для пользователя
buttons2 = [
        [InlineKeyboardButton(text="Новый запрос", callback_data="requests")],
        [InlineKeyboardButton(text="История запросов ", callback_data="history")],
        [InlineKeyboardButton(text="Посмотреть все ", callback_data="all")]
    ]
kb2 = InlineKeyboardMarkup(inline_keyboard=buttons2)

#когда пользователь написал сообщение
@dp.message()
async def start(message):
    id = message.from_user.id
    if not db.user_exist(id):#если пользователя нет в бд
        db.add_user(id)#добавляем
    status = db.get_field("users", id, "status")  # получаем статус пользователя
    db.update_field("users", id, "status", 1) #изменяем статус пользователя
    await message.answer("Главное меню:", reply_markup=kb2)#отправка сообщения с клавиатурой


    if status == 1:
        s = message.text
        db.update_field("users", id, "where fly from", s)
        db.update_field("users", id, "status", 2)
        await message.answer("Введите от куда хотите полететь:")

    elif status == 2:
        s = message.text
        db.update_field("users", id, "where to fly from", s)
        db.update_field("users", id, "status", 3)
        await message.answer("Введите день недели когда летие:")





#когда пользователь нажал на inline кнопку
@dp.callback_query()
async def start_call(call):
    id = call.from_user.id
    if not db.user_exist(id):#если пользователя нет в бд
        db.add_user(id)#добавляем
    if call.data == "requests":
        db.update_field("users", id, "status", 1)
        await call.answer("Введите куда хотите полететь:")

    #if call.data == "yes": проверка нажатия на кнопку
    #await call.answer("Оповещение сверху")
    #await call.message.answer("Отправка сообщения")
    #await call.message.edit_text("Редактирование сообщения")
    #await call.message.delete()#удаление сообщения
    await bot.answer_callback_query(call.id)#ответ на запрос, чтобы бот не зависал

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
