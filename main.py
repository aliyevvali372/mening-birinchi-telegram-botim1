from dataclasses import dataclass
#
# from telebot import TeleBot,types
# import json
# from buttons import postBtns
#
# TOKEN = "8617991263:AAGXFtwSe3_K5e7U_D3-QnedlPW4MfrKSXE"
#
# bot = TeleBot(token=TOKEN)
# def userinfo(msg):
#     with open("data.json","r") as f:
#         data = json.load(f)
#     if str(msg.from_user.id) not in data["users"].keys():
#         foolname = ""
#         username = ""
#         if msg.from_user.username:
#             username = msg.from_user.username
#         if msg.from_user.last_name:
#             foolname = msg.from_user.last_name + " "
#         if msg.from_user.first_name:
#             foolname = msg.from_user.first_name
#         data["users"][msg.from_user.id] = {
#             "username": username,
#             "first_name": foolname,
#         }
#         with open("data.json","w") as f:
#             json.dump(data,f,indent=4)
#
#
# def readuser(msg):
#     with open("data.json","r") as f:
#         data = json.load(f)
#     xabar = " "
#     if str(msg.from_user.id) not in data["leaders"].keys():
#
#         for k,q in data["users"].items():
#             xabar += f"id raqami: {k}\nismi: {q['faolname']}\n"
#             if msg.from_user.username:
#                 xabar += f"username: {q['username']}\n"
#             if "tel" in q.keys():
#                 xabar += f"tel raqami: {q['tel']}\n"
#     return xabar
#
#
# @bot.message_handler(commands=['start'])
# def start(msg: types.Message):
#     userinfo(msg)
#
#     kv = types.KeyboardButton(reasize_keybard=True, row_width=1)
#     bot.send_message(msg.from_user.id,readuser(msg))
#
#     kbc = types.KeyboardButton(text="telefon raqamni yuborish",request_contact=True)
#     kbl = types.KeyboardButton(text="lakatsiyani yuborish",request_location=True)
#
#     kv.add(kbc,kbl)
#
#     bot
# from telebot import TeleBot, types
# import json
# TOKEN = "8617991263:AAGXFtwSe3_K5e7U_D3-QnedlPW4MfrKSXE"
# bot = TeleBot(TOKEN)
# def load_data():
#     try:
#         with open("data.json", "r") as f:
#             return json.load(f)
#     except:
#         data = {
#             "ovoz": {}
#         }
#         with open("data.json", "w") as f:
#             json.dump(data, f, indent=4)
#         return data
# def save_data(data):
#     with open("data.json", "w") as f:
#         json.dump(data, f, indent=4)
# ismlar = [
#     "sherzod",
#     "bobir",
#     "hasan"
# ]
# def tugmalar():
#     data = load_data()
#     natija = {}
#     for m in ismlar:
#         natija[m] = 0
#     for ovoz in data["ovozlar"].values():
#         natija[ovoz] += 1
#     saralangan = sorted(
#         natija.items(),
#         key=lambda x: x[1],
#         reverse=True
#     )
#     markup = types.InlineKeyboardMarkup(row_width=1)
#     for nom, soni in saralangan:
#         markup.add(
#             types.InlineKeyboardButton(
#                 text=f"{nom} ({soni} ovoz)",
#                 callback_data=nom
#             )
#         )
#     return markup
# @bot.message_handler(commands=["start"])
# def start(msg):
#     bot.send_message(
#         msg.chat.id,
#         "qaysi ismga ovoz berasiz",
#         reply_markup=tugmalar()
#     )
# @bot.callback_query_handler(func=lambda call: True)
# def vote(call):
#     data = load_data()
#     user_id = str(call.from_user.id)
#     if user_id in data["ovozlar"]:
#         bot.answer_callback_query(
#             call.id,
#             "Siz allaqachon ovoz bergansiz!"
#         )
#         return
#     data["ovozlar"][user_id] = call.data
#     save_data(data)
#     bot.edit_message_text(
#         chat_id=call.message.chat.id,
#         message_id=call.message.message_id,
#         text="Ovozlar holati:",
#         reply_markup=tugmalar()
#     )
#     bot.answer_callback_query(
#         call.id,
#         f"{call.data} ismga ovoz berdingiz!"
#     )
# bot.polling()

from telebot import TeleBot, types
import json
TOKEN = "8617991263:AAGXFtwSe3_K5e7U_D3-QnedlPW4MfrKSXE"
bot = TeleBot(TOKEN)


def load_data():
    try:
        with open("data.json","r") as f:
            return json.load(f)
    except:
        data = {
        "channels": [
            "https://t.me/me_islom_252"
        ],
        "instagram": "@Mr_islom_252",
        }

        with open("data.json", "w") as file:
            json.dump(data, file, indent=4)

        return data

def checksub(msg):
    data = load_data()
    user = msg.from_user.id

    for channel in data["channels"]:
        try:
            status = bot.get_chat_member(
                channel.replace("https://t.me/", "@"),
                user
            ).status

            if status not in ["member", "administrator", "creator"]:
                return False
        except:
            return False
        else:
            return True
def subbitons(msg):
    data = load_data()
    user = msg.from_user.id
    keyboard = types.InlineKeyboardMarkup(row_width=1)

    for i, channel in enumerate(data["channels"], start=1):
        try:
            status = bot.get_chat_member(
                channel.replace("https://t.me/", "@"),
                user
            ).status

            if status not in ["member", "administrator", "creator"]:

                keyboard.add(
                    types.InlineKeyboardButton(
                        text=f"{i}-Telegram kanal",
                        url=channel
                    )
                )
        except:
            keyboard.add(
                types.InlineKeyboardButton(
                    text=f"{i}-Telegram kanal",
                    url=channel
                )
            )

        keyboard.add(
            types.InlineKeyboardButton(
                text=" Instagram",
                url=f"https://instagram.com/{data['instagram'].replace('@', '')}"
            )
        )

        keyboard.add(
            types.InlineKeyboardButton(
                text=" Tekshirish",
                callback_data="checksub"
            )
        )

        return keyboard

    @bot.message_handler(commands=["start"])
    def start(msg):

        if checksub(msg):
            bot.send_message(
                msg.chat.id,
                "Siz barcha kanallarga obuna bo‘lgansiz "
            )

        else:
            bot.send_message(
                msg.chat.id,
                "️ Avval kanallarga obuna bo‘ling:",
                reply_markup=subbuttons(msg)
            )

    @bot.callback_query_handler(func=lambda call: call.data == "checksub")
    def check(call):

        if checksub(call.message):
            bot.edit_message_text(
                "Obuna tasdiqlandi ",
                call.message.chat.id,
                call.message.message_id
            )

        else:
            bot.answer_callback_query(
                call.id,
                " Siz hali kanalga obuna bo‘lmadingiz!"
            )

    print("Bot ishga tushdi...")
    bot.infinity_polling()

