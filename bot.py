import telebot
import schedule
import time
import threading
from datetime import datetime
from flask import Flask

# --- إعداد Flask عشان ريندر ما يقفل البوت ---
app = Flask('')

@app.route('/')
def home():
    return "البوت شغال الآن!"

def run_flask():
    app.run(host='0.0.0.0', port=8080)

# --- إعدادات البوت ---
TOKEN = '8909412584:AAGto9jAEJnyGyQMcSmCyoRcqm10LHYINkk'
bot = telebot.TeleBot(TOKEN)

# قاعدة المعرفة (Knowledge Base)
LECTURES = {
    "Saturday": "الذكاء الاصطناعي - 09:00 ص",
    "Sunday": "هندسة البرمجيات - 11:00 ص",
    "Monday": "قواعد البيانات - 08:00 ص",
    "Tuesday": "نظم التشغيل - 10:00 ص",
    "Wednesday": "شبكات الحاسوب - 12:00 م"
}

students_list = set()

def broadcast(text):
    for chat_id in students_list:
        try:
            bot.send_message(chat_id, text)
        except: pass

def send_daily_reminder():
    day = datetime.now().strftime('%A')
    if day in LECTURES:
        broadcast(f"⏰ تذكير ذكي: محاضرتكم اليوم هي ({LECTURES[day]}). يرجى الحضور.")

# جدولة التذكير (يتم ضبطها حسب توقيت السيرفر)
schedule.every().day.at("06:00").do(send_daily_reminder) 

@bot.message_handler(commands=['start'])
def welcome(message):
    students_list.add(message.chat.id)
    bot.reply_to(message, "🤖 أهلاً بك! أنا وكيلك الذكي للمحاضرات، سأقوم بتذكيرك تلقائياً.")

@bot.message_handler(func=lambda message: True)
def handle_ai_logic(message):
    students_list.add(message.chat.id)
    text = message.text.lower()
    
    # محرك الاستنتاج (Inference Engine) - المحاضرة 1
    if "جدول" in text or "مواعيد" in text:
        res = "📚 قاعدة المعرفة (الجدول):\n" + "\n".join([f"• {k}: {v}" for k, v in LECTURES.items()])
        bot.send_message(message.chat.id, res)
    elif "اليوم" in text:
        day = datetime.now().strftime('%A')
        bot.reply_to(message, f"محاضرة اليوم ({day}): {LECTURES.get(day, 'لا يوجد')}")
    else:
        bot.reply_to(message, "أنا بوت أعمل بنظام الخبير (Expert System)، اسألني عن 'الجدول' وسأجيبك.")

def run_scheduler():
    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    # تشغيل Flask في خيط
    threading.Thread(target=run_flask).start()
    # تشغيل المجدول في خيط
    threading.Thread(target=run_scheduler, daemon=True).start()
    # تشغيل البوت
    print("✅ البوت شغال 24/7...")
    bot.infinity_polling()
