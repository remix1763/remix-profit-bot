import os
import logging
import telebot
from flask import Flask, request
import threading
import time

# Настройка логирования
logging.basicConfig(level=logging.INFO)

# Токен берется из переменных окружения (безопасно)
TOKEN = os.environ.get('TELEGRAM_TOKEN')
if not TOKEN:
    raise ValueError("No TELEGRAM_TOKEN found in environment variables")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

# Словарь для хранения состояния пользователей (упрощенно)
user_data = {}

# ================== КОМАНДЫ БОТА ==================

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, 
        "🤖 **Remix Profit Bot 2026**\n\n"
        "Доступные команды:\n"
        "/calc_musk [рынок] — прогноз по Илону\n"
        "/calc_bots_trump [рынок] — анализ ботов по Трампу\n"
        "/compare [рынок] — сравнение стратегий\n"
        "/status — статус бота\n"
        "/help — помощь"
    )

@bot.message_handler(commands=['help'])
def send_help(message):
    bot.reply_to(message,
        "📚 **Как пользоваться:**\n\n"
        "Пример: /calc_musk elon-tweets-feb19-feb21-2026\n\n"
        "Доступные рынки:\n"
        "• elon-tweets-feb19-feb21-2026\n"
        "• trump-2028-presidential-nominee\n"
        "• elon-tweets-feb26-feb28-2026\n\n"
        "Больше данных добавляются автоматически"
    )

@bot.message_handler(commands=['status'])
def send_status(message):
    bot.reply_to(message,
        "✅ **Бот активен**\n"
        "📅 Дата: 23 февраля 2026\n"
        "📊 Режим: онлайн\n"
        "👁 noovd-модуль: готов к активации"
    )

@bot.message_handler(commands=['calc_musk'])
def calc_musk(message):
    try:
        args = message.text.split()
        if len(args) < 2:
            bot.reply_to(message, "❗ Укажи рынок. Пример: /calc_musk elon-tweets-feb19-feb21-2026")
            return
        
        market = args[1]
        
        # Имитация расчета (в реальном коде здесь будет анализ данных)
        response = (
            f"🧠 **РЕЖИМ: УПОР НА МАСКА**\n"
            f"Рынок: {market}\n"
            f"─────────────────────\n"
            f"📅 КОНТЕКСТ:\n"
            f"• Запуск Starship: 24.02.2026\n"
            f"• Нейро-твиты: +40% активность\n\n"
            f"🎯 ПРОГНОЗ:\n"
            f"120-140 твитов (вероятность 68%)\n\n"
            f"📊 РЕКОМЕНДАЦИЯ:\n"
            f"Купить '151-200' @ $0.14\n"
            f"Хедж: '201+' @ $0.10\n"
            f"─────────────────────\n"
            f"[🤖 Рассчитать позицию] [📈 Точность: 72%]"
        )
        bot.reply_to(message, response)
    except Exception as e:
        bot.reply_to(message, f"❌ Ошибка: {str(e)}")

@bot.message_handler(commands=['calc_bots_trump'])
def calc_bots_trump(message):
    try:
        args = message.text.split()
        if len(args) < 2:
            bot.reply_to(message, "❗ Укажи рынок")
            return
        
        market = args[1]
        
        response = (
            f"🤖 **РЕЖИМ: УПОР НА БОТОВ (ТРАМП)**\n"
            f"Рынок: {market}\n"
            f"─────────────────────\n"
            f"📊 СТАКАНЫ:\n"
            f"• Trump: $0.04 (объём $120K)\n"
            f"• Vance: $0.52 (объём $450K)\n\n"
            f"🎯 СТРАТЕГИЯ БОТОВ:\n"
            f"Копировать institutional flow:\n"
            f"Купить Vance @ $0.52\n"
            f"Хедж Trump @ $0.04\n"
            f"─────────────────────\n"
            f"[🔄 Сравнить с фундаменталом]"
        )
        bot.reply_to(message, response)
    except Exception as e:
        bot.reply_to(message, f"❌ Ошибка: {str(e)}")

@bot.message_handler(commands=['compare'])
def compare_strategies(message):
    try:
        args = message.text.split()
        if len(args) < 2:
            bot.reply_to(message, "❗ Укажи рынок")
            return
        
        market = args[1]
        
        response = (
            f"🔄 **СРАВНЕНИЕ СТРАТЕГИЙ**\n"
            f"Рынок: {market}\n"
            f"─────────────────────\n"
            f"🤖 Боты-Илон: 101-150 @ $0.70 (точность 72%)\n"
            f"🧠 Фундаментал-Илон: 151-200 @ $0.14 (точность 68%)\n"
            f"🤖 Боты-Трамп: Vance @ $0.52 (точность 70%)\n"
            f"🗽 Фундаментал-Трамп: Trump @ $0.04 (точность 58%)\n\n"
            f"⚖️ **РЕКОМЕНДАЦИЯ:**\n"
            f"70% капитала → Боты-Илон\n"
            f"20% капитала → Фундаментал-Трамп\n"
            f"10% → кэш\n"
            f"─────────────────────\n"
            f"[💾 Сохранить портфель]"
        )
        bot.reply_to(message, response)
    except Exception as e:
        bot.reply_to(message, f"❌ Ошибка: {str(e)}")

@bot.message_handler(func=lambda msg: True)
def echo_all(message):
    bot.reply_to(message, f"Ты написал: {message.text}\nИспользуй /help для списка команд")

# ================== ВЕБ-СЕРВЕР ДЛЯ RENDER ==================

@app.route('/')
def index():
    return "Remix Profit Bot is running!"

@app.route('/health')
def health():
    return "OK", 200

@app.route(f'/{TOKEN}', methods=['POST'])
def webhook():
    json_str = request.get_data().decode('UTF-8')
    update = telebot.types.Update.de_json(json_str)
    bot.process_new_updates([update])
    return "OK", 200

# ================== ЗАПУСК ==================

def run_bot():
    """Запуск бота в отдельном потоке"""
    try:
        # Удаляем старый вебхук на всякий случай
        bot.remove_webhook()
        time.sleep(1)
        # Устанавливаем вебхук
        webhook_url = f"https://{os.environ.get('RENDER_EXTERNAL_HOSTNAME', 'localhost')}/{TOKEN}"
        bot.set_webhook(url=webhook_url)
        logging.info(f"Webhook set to {webhook_url}")
    except Exception as e:
        logging.error(f"Failed to set webhook: {e}")

if __name__ == '__main__':
    # В отдельном потоке запускаем проверку/настройку вебхука
    threading.Thread(target=run_bot, daemon=True).start()
    
    # Запускаем Flask сервер
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)