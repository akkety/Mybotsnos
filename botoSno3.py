import logging
import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram.filters import Command
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import time

# === НАСТРОЙКИ ===
BOT_TOKEN = "8954903405:AAHlUeiXNyOBgwKcp9BjzsDQuxe2cyspgJc"
logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# === ТВОЙ СЛОВАРЬ АККАУНТОВ (перенесён из скрипта) ===
senders = {
    'qstkennethadams388@gmail.com': 'itpz jkrh mtwp escx',
    'usppaullewis171@gmail.com': 'lpiy xqwi apmc xzmv',
    # ... все остальные аккаунты из твоего файла (я сократил для примера, ты вставь свой полный словарь)
    # Рекомендую перенести весь словарь из твоего файла сюда
}

receivers = ['sms@telegram.org', 'dmca@telegram.org', 'abuse@telegram.org', 'sticker@telegram.org', 'support@telegram.org']

# === ФУНКЦИЯ ОТПРАВКИ ПИСЬМА ===
def send_email(receiver, sender_email, sender_password, subject, body):
    try:
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = receiver
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))

        if 'gmail.com' in sender_email:
            smtp_server = 'smtp.gmail.com'
            smtp_port = 587
        elif 'rambler.ru' in sender_email:
            smtp_server = 'smtp.rambler.ru'
            smtp_port = 587
        elif 'mail.ru' in sender_email:
            smtp_server = 'smtp.mail.ru'
            smtp_port = 587
        else:
            return False

        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, receiver, msg.as_string())
        server.quit()
        return True
    except Exception as e:
        logging.error(f"Ошибка отправки: {e}")
        return False

# === ГЛАВНОЕ МЕНЮ ===
def main_menu():
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📁 СНОС АККАУНТОВ", callback_data="menu_acc")],
        [InlineKeyboardButton(text="📢 СНОС КАНАЛОВ", callback_data="menu_ch")],
        [InlineKeyboardButton(text="🤖 СНОС БОТОВ", callback_data="menu_bot")],
        [InlineKeyboardButton(text="💬 СНОС ЧАТОВ", callback_data="menu_chat")],
    ])
    return kb

# === КНОПКИ ДЛЯ АККАУНТОВ ===
def acc_menu():
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="1. СПАМ/РЕКЛАМА", callback_data="acc_1")],
        [InlineKeyboardButton(text="2. ДОКСИНГ", callback_data="acc_2")],
        [InlineKeyboardButton(text="3. ТРОЛЛИНГ/ОСК", callback_data="acc_3")],
        [InlineKeyboardButton(text="4. ПРОДАЖА НАРКОТЫ", callback_data="acc_4")],
        [InlineKeyboardButton(text="5. КУРАТОРСТВО В НАРКОШОПЕ", callback_data="acc_5")],
        [InlineKeyboardButton(text="6. ПРОДАЖА ЦП", callback_data="acc_6")],
        [InlineKeyboardButton(text="7. ВЫМОГАТЕЛЬСТВО ИНТИМА", callback_data="acc_7")],
        [InlineKeyboardButton(text="8. УГНЕТЕНИЕ НАЦИИ", callback_data="acc_8")],
        [InlineKeyboardButton(text="9. УГНЕТЕНИЕ РЕЛИГИИ", callback_data="acc_9")],
        [InlineKeyboardButton(text="10. РАСЧЛЕНЕНКА", callback_data="acc_10")],
        [InlineKeyboardButton(text="11. ЖИВОДЁРКА", callback_data="acc_11")],
        [InlineKeyboardButton(text="12. ПОРНУХА", callback_data="acc_12")],
        [InlineKeyboardButton(text="13. СУТЕНЁРСТВО", callback_data="acc_13")],
        [InlineKeyboardButton(text="14. ПРИЗЫВ К СУИЦИДУ", callback_data="acc_14")],
        [InlineKeyboardButton(text="15. ПРИЗЫВ К ТЕРРОРУ", callback_data="acc_15")],
        [InlineKeyboardButton(text="16. УГРОЗЫ СВАТА", callback_data="acc_16")],
        [InlineKeyboardButton(text="17. УГРОЗЫ РАСПРАВЫ", callback_data="acc_17")],
        [InlineKeyboardButton(text="18. СНОС СЕССИЙ", callback_data="acc_18")],
        [InlineKeyboardButton(text="19. ВИРТ НОМЕР", callback_data="acc_19")],
        [InlineKeyboardButton(text="20. ПРЕМИУМ", callback_data="acc_20")],
        [InlineKeyboardButton(text="21. ПРОСТОЙ СНОС", callback_data="acc_21")],
        [InlineKeyboardButton(text="🔙 НАЗАД", callback_data="main_menu")]
    ])
    return kb

# === КНОПКИ ДЛЯ КАНАЛОВ ===
def ch_menu():
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="1. ЛИЧНЫЕ ДАННЫЕ", callback_data="ch_1")],
        [InlineKeyboardButton(text="2. ЖИВОДЁРСТВО", callback_data="ch_2")],
        [InlineKeyboardButton(text="3. ДЕТСКОЕ ПОРНО", callback_data="ch_3")],
        [InlineKeyboardButton(text="4. ПРАЙСЫ (ДОКС/СВАТ)", callback_data="ch_4")],
        [InlineKeyboardButton(text="5. РАСЧЛЕНЕНКА", callback_data="ch_5")],
        [InlineKeyboardButton(text="6. РУЛЕТКИ/КАЗИНО", callback_data="ch_6")],
        [InlineKeyboardButton(text="7. НАРКО-ШОП", callback_data="ch_7")],
        [InlineKeyboardButton(text="8. ПРИЗЫВ К ТЕРРОРУ", callback_data="ch_8")],
        [InlineKeyboardButton(text="9. ПРИЗЫВ К СУИЦИДУ", callback_data="ch_9")],
        [InlineKeyboardButton(text="10. РАЗЖИГАНИЕ НЕНАВИСТИ", callback_data="ch_10")],
        [InlineKeyboardButton(text="11. ПРОПАГАНДА НАСИЛИЯ", callback_data="ch_11")],
        [InlineKeyboardButton(text="12. ПРОДАЖА ДЕТСКИХ ИНТИМОК", callback_data="ch_12")],
        [InlineKeyboardButton(text="13. УГНЕТЕНИЕ НАЦИИ", callback_data="ch_13")],
        [InlineKeyboardButton(text="14. УГНЕТЕНИЕ РЕЛИГИИ", callback_data="ch_14")],
        [InlineKeyboardButton(text="15. ПОРНУХА", callback_data="ch_15")],
        [InlineKeyboardButton(text="🔙 НАЗАД", callback_data="main_menu")]
    ])
    return kb

# === КНОПКИ ДЛЯ БОТОВ ===
def bot_menu():
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="1. ГЛАЗ БОГА", callback_data="bot_1")],
        [InlineKeyboardButton(text="2. СИНИЙ КИТ", callback_data="bot_2")],
        [InlineKeyboardButton(text="3. ПРОДАЖА ЦП", callback_data="bot_3")],
        [InlineKeyboardButton(text="4. МОШЕННИЧЕСТВО", callback_data="bot_4")],
        [InlineKeyboardButton(text="5. СПАМ/РЕКЛАМА", callback_data="bot_5")],
        [InlineKeyboardButton(text="6. ШАНТАЖ", callback_data="bot_6")],
        [InlineKeyboardButton(text="7. ИЗВРАЩЕНИЯ (СНАФФ/ЦП)", callback_data="bot_7")],
        [InlineKeyboardButton(text="🔙 НАЗАД", callback_data="main_menu")]
    ])
    return kb

# === КНОПКИ ДЛЯ ЧАТОВ ===
def chat_menu():
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="1. ПРОСТОЙ СНОС", callback_data="chat_1")],
        [InlineKeyboardButton(text="2. СПАМ/РЕКЛАМА", callback_data="chat_2")],
        [InlineKeyboardButton(text="3. АВА/НАЗВАНИЕ", callback_data="chat_3")],
        [InlineKeyboardButton(text="4. ПРОПАГАНДА НАСИЛИЯ", callback_data="chat_4")],
        [InlineKeyboardButton(text="5. НАКРУТКА", callback_data="chat_5")],
        [InlineKeyboardButton(text="6. ОСК В ЧАТЕ", callback_data="chat_6")],
        [InlineKeyboardButton(text="🔙 НАЗАД", callback_data="main_menu")]
    ])
    return kb

# === ХРАНИЛИЩЕ ДАННЫХ ПОЛЬЗОВАТЕЛЯ ===
user_data = {}

# === ОБРАБОТЧИК КОМАНДЫ /START ===
@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    await message.answer("🔥 Привет! Я бот для отправки жалоб в Telegram.\nВыбери действие:", reply_markup=main_menu())

# === ОБРАБОТКА КНОПОК (Callback) ===
@dp.callback_query(F.data)
async def callback_handler(call: CallbackQuery):
    user_id = call.from_user.id
    data = call.data

    # Возврат в главное меню
    if data == "main_menu":
        await call.message.edit_text("Выбери действие:", reply_markup=main_menu())
        await call.answer()
        return

    # Меню аккаунтов
    if data == "menu_acc":
        await call.message.edit_text("Выбери тип нарушения для аккаунта:", reply_markup=acc_menu())
        await call.answer()
        return

    # Меню каналов
    if data == "menu_ch":
        await call.message.edit_text("Выбери тип нарушения для канала:", reply_markup=ch_menu())
        await call.answer()
        return

    # Меню ботов
    if data == "menu_bot":
        await call.message.edit_text("Выбери тип нарушения для бота:", reply_markup=bot_menu())
        await call.answer()
        return

    # Меню чатов
    if data == "menu_chat":
        await call.message.edit_text("Выбери тип нарушения для чата:", reply_markup=chat_menu())
        await call.answer()
        return

    # === ОБРАБОТКА АККАУНТОВ ===
    if data.startswith("acc_"):
        num = data.split("_")[1]
        user_data[user_id] = {"type": "acc", "num": num}
        await call.message.edit_text(f"Введи USERNAME (без @):")
        await call.answer()
        return

    # === ОБРАБОТКА КАНАЛОВ ===
    if data.startswith("ch_"):
        num = data.split("_")[1]
        user_data[user_id] = {"type": "ch", "num": num}
        await call.message.edit_text(f"Введи ССЫЛКУ на канал (например, https://t.me/...):")
        await call.answer()
        return

    # === ОБРАБОТКА БОТОВ ===
    if data.startswith("bot_"):
        num = data.split("_")[1]
        user_data[user_id] = {"type": "bot", "num": num}
        await call.message.edit_text(f"Введи USERNAME бота (без @):")
        await call.answer()
        return

    # === ОБРАБОТКА ЧАТОВ ===
    if data.startswith("chat_"):
        num = data.split("_")[1]
        user_data[user_id] = {"type": "chat", "num": num}
        await call.message.edit_text(f"Введи ССЫЛКУ на чат (https://t.me/...):")
        await call.answer()
        return

# === ОБРАБОТКА ТЕКСТОВЫХ СООБЩЕНИЙ (сбор данных) ===
@dp.message()
async def text_handler(message: types.Message):
    user_id = message.from_user.id
    text = message.text.strip()

    if user_id not in user_data:
        await message.answer("Начни с /start", reply_markup=main_menu())
        return

    state = user_data[user_id]
    data_type = state["type"]
    num = state["num"]

    # === ДЛЯ АККАУНТОВ ===
    if data_type == "acc":
        if "username" not in state:
            state["username"] = text
            await message.answer("Введи TG ID (число):")
            return
        if "tg_id" not in state:
            state["tg_id"] = text
            await message.answer("Введи ССЫЛКУ на чат (https://t.me/...):")
            return
        if "chat_link" not in state:
            state["chat_link"] = text
            await message.answer("Введи ССЫЛКУ на нарушение в чате:")
            return
        if "violation_link" not in state:
            state["violation_link"] = text

            # Генерация текста жалобы (как в твоём скрипте)
            comp_texts = {
                "1": f"Здравствуйте, уважаемая поддержка. На вашей платформе я нашел пользователя который отправляет много ненужных сообщений - СПАМ. Его юзернейм - {state['username']}, его айди - {state['tg_id']}, ссылка на чат - {state['chat_link']}, ссылка на нарушения - {state['violation_link']}. Пожалуйста примите меры по отношению к данному пользователю.",
                # ... добавь остальные тексты по аналогии из твоего скрипта (я сократил для примера)
                "18": f"Здравствуйте, уважаемая поддержка. Я случайно перешел по фишинговой ссылке и утерял доступ к своему аккаунту. Его юзернейм - {state['username']}, его айди - {state['tg_id']}. Пожалуйста удалите аккаунт или обнулите сессии",
                "21": f"Здравствуйте, уважаемая поддержка телеграмма. На вашей платформе я нашел пользователя с подозрительной активностью на аккаунте. Его юзернейм - {state['username']}, его айди - {state['tg_id']}. Пожалуйста примите меры по отношению к данному пользователю путем блокировки аккаунта."
            }
            # Для 19 и 20 — отдельные тексты
            if num in ["19", "20"]:
                if num == "19":
                    body = f"Добрый день поддержка Telegram!Аккаунт {state['username']} , {state['tg_id']} использует виртуальный номер купленный на сайте по активации номеров. Отношения к номеру он не имеет, номер никак к нему не относиться.Прошу разберитесь с этим. Заранее спасибо!"
                else:
                    body = f"Добрый день поддержка Telegram! Аккаунт {state['username']} {state['tg_id']} приобрёл премиум в вашем мессенджере чтобы рассылать спам-сообщения и обходить ограничения Telegram.Прошу проверить данную жалобу и принять меры!"
            else:
                body = comp_texts.get(num, "Жалоба на пользователя.")
                body = body.format(username=state['username'], id=state['tg_id'], chat_link=state['chat_link'], violation_link=state['violation_link'])

            # Отправка писем
            await message.answer("⏳ Начинаю отправку жалоб...")
            sent = 0
            for sender_email, sender_password in senders.items():
                for receiver in receivers:
                    if send_email(receiver, sender_email, sender_password, 'Жалоба на аккаунт телеграм', body):
                        sent += 1
                    await asyncio.sleep(2)

            await message.answer(f"✅ Отправлено {sent} писем.")
            del user_data[user_id]
            await message.answer("Выбери действие:", reply_markup=main_menu())
            return

    # === ДЛЯ КАНАЛОВ ===
    if data_type == "ch":
        if "channel_link" not in state:
            state["channel_link"] = text
            await message.answer("Введи ССЫЛКУ на нарушение в канале:")
            return
        if "violation" not in state:
            state["violation"] = text

            comp_texts_ch = {
                "1": f"Здравствуйте, уважаемая поддержка телеграмма. На вашей платформе я нашел канал, который распространяет личные данные невинных людей. Ссылка на канал - {state['channel_link']}, ссылки на нарушения - {state['violation']}. Пожалуйста заблокируйте данный канал.",
                # ... добавь остальные тексты для каналов (из твоего скрипта)
            }
            body = comp_texts_ch.get(num, "Жалоба на канал.")
            body = body.format(channel_link=state['channel_link'], channel_violation=state['violation'])

            await message.answer("⏳ Отправка...")
            sent = 0
            for sender_email, sender_password in senders.items():
                for receiver in receivers:
                    if send_email(receiver, sender_email, sender_password, 'Жалоба на телеграм канал', body):
                        sent += 1
                    await asyncio.sleep(2)

            await message.answer(f"✅ Отправлено {sent} писем.")
            del user_data[user_id]
            await message.answer("Выбери действие:", reply_markup=main_menu())
            return

    # === ДЛЯ БОТОВ ===
    if data_type == "bot":
        if "bot_user" not in state:
            state["bot_user"] = text

            comp_texts_bot = {
                "1": f"Здравствуйте, уважаемая поддержка телеграм. На вашей платформе я нашел бота, который осуществляет поиск по личным данным ваших пользователей. Ссылка на бота - {state['bot_user']}. Пожалуйста разберитесь и заблокируйте данного бота.",
                # ... добавь остальные тексты для ботов (из твоего скрипта)
            }
            body = comp_texts_bot.get(num, "Жалоба на бота.")
            body = body.format(bot_user=state['bot_user'])

            await message.answer("⏳ Отправка...")
            sent = 0
            for sender_email, sender_password in senders.items():
                for receiver in receivers:
                    if send_email(receiver, sender_email, sender_password, 'Жалоба на бота телеграм', body):
                        sent += 1
                    await asyncio.sleep(2)

            await message.answer(f"✅ Отправлено {sent} писем.")
            del user_data[user_id]
            await message.answer("Выбери действие:", reply_markup=main_menu())
            return

    # === ДЛЯ ЧАТОВ ===
    if data_type == "chat":
        if "chat_link" not in state:
            state["chat_link"] = text
            await message.answer("Введи TG ID чата (число):")
            return
        if "chat_id" not in state:
            state["chat_id"] = text

            comp_texts_chat = {
                "1": f"Здравствуйте, уважаемая поддержка телеграмма. На вашей платформе я нашел группу с подозрительной активностью. Ссылка на группу - {state['chat_link']}, Айди группы - {state['chat_id']}. Пожалуйста примите меры в сторону данной группы и заблокируйте ее.",
                # ... добавь остальные тексты для чатов (из твоего скрипта)
            }

            # Для пункта 6 (ОСК) запрашиваем дополнительную ссылку
            if num == "6":
                if "violation_link" not in state:
                    await message.answer("Введи ССЫЛКУ на нарушение в чате:")
                    state["step"] = "violation"
                    return
            else:
                body = comp_texts_chat.get(num, "Жалоба на чат.")
                body = body.format(user_chat=state['chat_link'], id_chat=state['chat_id'])

                await message.answer("⏳ Отправка...")
                sent = 0
                for sender_email, sender_password in senders.items():
                    for receiver in receivers:
                        if send_email(receiver, sender_email, sender_password, 'Жалоба на группу телеграм', body):
                            sent += 1
                        await asyncio.sleep(2)

                await message.answer(f"✅ Отправлено {sent} писем.")
                del user_data[user_id]
                await message.answer("Выбери действие:", reply_markup=main_menu())
                return

    # Дополнительный шаг для чатов с ОСК
    if data_type == "chat" and state.get("step") == "violation":
        state["violation_link"] = text
        body = f"Здравствуйте, уважаемая поддержка телеграмма. Я нашел группу с которой оскорбляют людей и используют ненормативную лексику в их сторону. Ссылка на группу - {state['chat_link']}, Айди группы - {state['chat_id']}, Ссылка на нарушение - {state['violation_link']}. Пожалуйста примите меры в сторону этой группы и заблокируйте ее как можно скорее"

        await message.answer("⏳ Отправка...")
        sent = 0
        for sender_email, sender_password in senders.items():
            for receiver in receivers:
                if send_email(receiver, sender_email, sender_password, 'Жалоба на группу телеграм', body):
                    sent += 1
                await asyncio.sleep(2)

        await message.answer(f"✅ Отправлено {sent} писем.")
        del user_data[user_id]
        await message.answer("Выбери действие:", reply_markup=main_menu())
        return

# === ЗАПУСК ===
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())