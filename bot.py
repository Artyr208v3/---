import telebot

TOKEN = '8289618210:AAHtvOS-3lh8lrQZExvK0dmLA1TL2A3sDwo'
SECRET_PASSWORD = 'Радкевич'

bot = telebot.TeleBot(TOKEN)

waiting_for_password = {}
SOURCE_CHAT_ID = 5244049580
SOURCE_MESSAGE_ID = 2 

@bot.message_handler(commands=['start'])
def send_welcome(message):
    """Обработчик команды /start"""
    user_id = message.from_user.id
    
    if SOURCE_CHAT_ID is None or SOURCE_MESSAGE_ID is None:
        bot.reply_to(
            message, 
            "Ошибка конфигурации бота. Администратор не указал исходное сообщение с файлом."
        )
        return
    
    waiting_for_password[user_id] = True
    bot.reply_to(message, "Привет! Я бот-путеводитель.\nПожалуйста, введите секретный пароль для получения файла.")

@bot.message_handler(func=lambda message: True)
def handle_password(message):
    """Обработчик всех текстовых сообщений"""
    user_id = message.from_user.id
    text = message.text.strip()

    if waiting_for_password.get(user_id, False):
        if text == SECRET_PASSWORD:
            try:

                if SOURCE_CHAT_ID is None or SOURCE_MESSAGE_ID is None:
                    bot.reply_to(
                        message, 
                        "Источник файла не настроен. Обратитесь к администратору."
                    )
                    waiting_for_password[user_id] = False
                    return
                bot.forward_message(
                    chat_id=message.chat.id,  
                    from_chat_id=SOURCE_CHAT_ID, 
                    message_id=SOURCE_MESSAGE_ID 
                )
                
                bot.send_message(
                    message.chat.id,
                    "Ваш Путеводитель по стайлингам!  \n\nЕсли возникнут вопросы, пишите @Radkevich_Raisa \n\nС праздником Вас! С 8 марта 🌼🌸🌺"
                )
                
                waiting_for_password[user_id] = False
                
            except Exception as e:
                bot.reply_to(message, f"Произошла ошибка при пересылке файла: {e}")
                waiting_for_password[user_id] = False
        else:
            bot.reply_to(message, "Неверный пароль. Попробуйте еще раз, либо введите /start для начала заново.")
    else:
        bot.reply_to(message, "Пожалуйста, введите команду /start для начала работы.")


@bot.message_handler(func=lambda message: True, content_types=['document', 'photo', 'audio', 'video'])
def handle_other_content(message):
    """Обработчик для сообщений, не являющихся текстом"""
    user_id = message.from_user.id
    if waiting_for_password.get(user_id, False):
        bot.reply_to(message, "Пожалуйста, введите текстовый пароль.")
    else:
        bot.reply_to(message, "Пожалуйста, введите команду /start для начала работы.")


@bot.message_handler(commands=['status'])
def show_status(message):
    """Команда для просмотра статуса источника"""
    if SOURCE_CHAT_ID and SOURCE_MESSAGE_ID:
        bot.reply_to(
            message,
            f"Источник файла настроен:\n"
            f"Чат ID: {SOURCE_CHAT_ID}\n"
            f"Сообщение ID: {SOURCE_MESSAGE_ID}"
        )
    else:
        bot.reply_to(message, "Источник файла НЕ настроен.")


if __name__ == '__main__':
    print("Бот запущен...")
    bot.infinity_polling()