# admin.py
from telebot import TeleBot

# চেক করা ইউজার চ্যানেলে জয়েন আছে কিনা
def check_user_joined(bot: TeleBot, user_id, channel_username):
    try:
        member = bot.get_chat_member(channel_username, user_id)
        if member.status in ['creator', 'administrator', 'member']:
            return True
        return False
    except Exception as e:
        print(f"Error checking join: {e}")
        return False

# ১০ সংখ্যার আইডি চেক করার লজিক
def is_valid_id(text):
    if len(text) == 10 and text.isdigit():
        return True
    return False