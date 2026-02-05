# keyboards.py
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
import config

# চ্যানেল জয়েন বাটন
def join_channel_keyboard():
    markup = InlineKeyboardMarkup()
    btn1 = InlineKeyboardButton("📢 Join Channel", url=config.CHANNEL_LINK)
    btn2 = InlineKeyboardButton("✅ Joined", callback_data="check_join")
    markup.add(btn1)
    markup.add(btn2)
    return markup

# রেজিস্ট্রেশন বাটন
def registration_keyboard():
    markup = InlineKeyboardMarkup()
    btn_1x = InlineKeyboardButton("®️ Registration 1xBet", url=config.LINK_1XBET)
    btn_mel = InlineKeyboardButton("®️ Registration Melbet", url=config.LINK_MELBET)
    btn_done = InlineKeyboardButton("✅ DONE / NEXT", callback_data="input_id_step")
    
    markup.add(btn_1x)
    markup.add(btn_mel)
    markup.add(btn_done)
    return markup

# হ্যাক বাটন (Play with Hack)
def hack_menu_keyboard():
    markup = InlineKeyboardMarkup()
    btn = InlineKeyboardButton("🚀 PLAY WITH HACK", callback_data="open_hack_options")
    markup.add(btn)
    return markup

# অ্যাপেল ওপেন বাটন (Web App)
def web_app_keyboard():
    markup = InlineKeyboardMarkup()
    # এখানে ওয়েব অ্যাপ সেট করা হয়েছে
    web_info = WebAppInfo(url=config.WEB_APP_URL)
    btn = InlineKeyboardButton("🍎 Apple Open", web_app=web_info)
    markup.add(btn)
    return markup