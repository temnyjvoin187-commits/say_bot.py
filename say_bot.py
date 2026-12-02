import telebot
from telebot import types

bot = telebot.TeleBot("BOT_TOKEN")

my_text = "Адрес: UQCrVGDaLjoupCU4Fl9HKLOX6li8nYddtjjaZ_470afn0tZK\nКошелёк: Тонкипер"

@bot.message_handler(commands=["details"])
def send_details(message):
    bot.send_message(message.chat.id, my_text)

@bot.inline_handler(lambda query: True)
def query_text(inline_query):
# Создаем контент (короткая строка)
    content = types.InputTextMessageContent(message_text=my_text)

# Создаем карточку (короткие строки)
    res = types.InlineQueryResultArticle(
        id='1',
        title='Реквизиты',
        input_message_content=content
)

# Отправляем
    bot.answer_inline_query(inline_query.id, [res])
if True:
    bot.infinity_polling()
