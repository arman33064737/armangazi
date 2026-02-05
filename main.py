# main.py
import telebot
import time
import random
from telebot import types
import config
import keyboards
import admin

# বট ইনিশিলাইজ করা
bot = telebot.TeleBot(config.BOT_TOKEN)

# 1. START COMMAND - রেনডম ইমেজ এবং চ্যানেল জয়েন
@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_id = message.from_user.id
    
    # রেনডম ইমেজ সিলেক্ট করা
    random_img = random.choice(config.RANDOM_IMAGES)
    
    caption = f"হ্যালো {message.from_user.first_name}!\nবটটি ব্যবহার করতে হলে অবশ্যই আমাদের চ্যানেলে জয়েন করতে হবে।"
    
    try:
        bot.send_photo(message.chat.id, random_img, caption=caption, reply_markup=keyboards.join_channel_keyboard())
    except:
        bot.send_message(message.chat.id, caption, reply_markup=keyboards.join_channel_keyboard())

# 2. JOIN CHECK CALLBACK
@bot.callback_query_handler(func=lambda call: call.data == "check_join")
def verify_join(call):
    is_joined = admin.check_user_joined(bot, call.from_user.id, config.REQUIRED_CHANNEL)
    
    if is_joined:
        bot.delete_message(call.message.chat.id, call.message.message_id)
        # জয়েন হয়ে গেলে প্রমো কোড মেনু দেখাবে
        show_promo_menu(call.message)
    else:
        bot.answer_callback_query(call.id, "❌ আপনি এখনো চ্যানেলে জয়েন করেননি!", show_alert=True)

# প্রমো মেনু ফাংশন
def show_promo_menu(message):
    bot.send_message(message.chat.id, config.PROMO_TEXT, parse_mode="HTML", reply_markup=keyboards.registration_keyboard())

# 3. ID INPUT REQUEST
@bot.callback_query_handler(func=lambda call: call.data == "input_id_step")
def ask_for_id(call):
    msg = bot.send_message(call.message.chat.id, "আপনার ১০ সংখ্যার (10 Digit) প্লেয়ার আইডি দিন:")
    # পরের স্টেপে আইডি ইনপুট নেবে
    bot.register_next_step_handler(msg, process_id_step)

# 4. PROCESS ID & FAKE VERIFICATION
def process_id_step(message):
    user_input = message.text
    
    if admin.is_valid_id(user_input):
        # ফেইক লোডিং বা ভেরিফিকেশন স্টাইল
        loading_msg = bot.reply_to(message, "⏳ Checking ID in Database...")
        time.sleep(2) # ২ সেকেন্ড ওয়েট
        bot.edit_message_text("🔄 Verifying your Promo Code...", chat_id=message.chat.id, message_id=loading_msg.message_id)
        time.sleep(2)
        
        bot.delete_message(message.chat.id, loading_msg.message_id)
        bot.reply_to(message, "✅ ID Verified Successfully!")
        
        # হ্যাক মেনু শো করা
        show_hack_menu(message)
    else:
        bot.reply_to(message, "❌ ভুল আইডি! দয়া করে সঠিক ১০ সংখ্যার আইডি দিন। আবার চেষ্টা করুন।")
        # আবার আইডি চাইবে না, ইউজারকে আবার /start বা বাটন চাপতে হবে অথবা আপনি চাইলে লুপ করতে পারেন।

# 5. PLAY WITH HACK MENU
def show_hack_menu(message):
    caption = "Apple Fortune Hack Ready. Click below to Start."
    try:
        bot.send_photo(message.chat.id, config.HACK_MENU_IMAGE, caption=caption, reply_markup=keyboards.hack_menu_keyboard())
    except:
        bot.send_message(message.chat.id, caption, reply_markup=keyboards.hack_menu_keyboard())

# 6. FINAL WEB APP BUTTON
@bot.callback_query_handler(func=lambda call: call.data == "open_hack_options")
def open_web_app_option(call):
    bot.delete_message(call.message.chat.id, call.message.message_id)
    
    caption = "👇 Click 'Apple Open' to start the hack tool."
    
    try:
        bot.send_photo(call.message.chat.id, config.FINAL_APP_IMAGE, caption=caption, reply_markup=keyboards.web_app_keyboard())
    except:
        bot.send_message(call.message.chat.id, caption, reply_markup=keyboards.web_app_keyboard())

# বট চালু রাখা
print("Bot is running...")
bot.infinity_polling()