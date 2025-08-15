from aiogram import Bot, Dispatcher, types
import asyncio

TOKEN = "7602103457:AAFpyw9I6fawsvvye0TH_SPojXaadT_NAvc"
CHANNEL_USERNAME = "@fizika_press"

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

questions = [
    {"question": "1. Yorug‘lik tezligi necha m/s?", "options": ["3×10^8", "1.5×10^8", "3×10^6"], "answer": 0},
    {"question": "2. Og‘irlik kuchi formulasi qaysi?", "options": ["F=ma", "F=mg", "F=mv"], "answer": 1},
    {"question": "3. Suvning qaynash temperaturasi?", "options": ["90°C", "100°C", "120°C"], "answer": 1},
    {"question": "4. 1 kWh energiya necha Joule?", "options": ["3.6×10^6", "3600", "36×10^6"], "answer": 0},
    {"question": "5. Qaysi sayyora eng kichik?", "options": ["Merkuriy", "Mars", "Pluton"], "answer": 0},
    {"question": "6. Nyutonning birinchi qonuni nima haqida?", "options": ["Inersiya", "Tezlanish", "Gravitatsiya"], "answer": 0},
    {"question": "7. Elektr toki kuchi birligi?", "options": ["Volt", "Amper", "Om"], "answer": 1},
    {"question": "8. Havo qarshiligi kuchini o‘rganadigan bo‘lim?", "options": ["Optika", "Mexanika", "Aerodinamika"], "answer": 2},
    {"question": "9. Kuch momenti formulasi?", "options": ["M=Fd", "M=ma", "M=mv"], "answer": 0},
    {"question": "10. Yerning sun’iy yo‘ldoshi?", "options": ["Oy", "Mars", "Venera"], "answer": 0},
    {"question": "11. Volt birligi qaysi kattalik?", "options": ["Kuchlanish", "Tok", "Quvvat"], "answer": 0},
    {"question": "12. Elektr zaryadi birligi?", "options": ["Kulon", "Volt", "Vatt"], "answer": 0},
    {"question": "13. Vakuumda tovush tezligi?", "options": ["0 m/s", "340 m/s", "1500 m/s"], "answer": 0},
    {"question": "14. 1 atm bosim nechaga teng?", "options": ["101325 Pa", "100000 Pa", "98000 Pa"], "answer": 0},
    {"question": "15. Qaysi rang eng katta to‘lqin uzunligiga ega?", "options": ["Qizil", "Ko‘k", "Yashil"], "answer": 0},
    {"question": "16. Potensial energiya formulasi?", "options": ["E=mv^2", "E=mgh", "E=1/2mv^2"], "answer": 1},
    {"question": "17. Kinetik energiya formulasi?", "options": ["E=mv^2", "E=1/2mv^2", "E=mgh"], "answer": 1},
    {"question": "18. Qaysi modda eng yaxshi issiqlik o‘tkazadi?", "options": ["Metall", "Yog‘och", "Plastmassa"], "answer": 0},
    {"question": "19. 1 mol modda nechta zarracha?", "options": ["6.02×10^23", "3.14×10^7", "9.81×10^5"], "answer": 0},
    {"question": "20. Issiqlik o‘tkazuvchanligi eng past bo‘lgan gaz?", "options": ["Geliy", "Havo", "Vodorod"], "answer": 0},
    {"question": "21. Suvning eng katta zichligi?", "options": ["0°C", "4°C", "100°C"], "answer": 1},
    {"question": "22. Arximed qonuni nimani tushuntiradi?", "options": ["Yengillik kuchi", "Gravitatsiya", "Tezlanish"], "answer": 0},
    {"question": "23. Qaysi kattalik skalyar?", "options": ["Tezlik", "Masofa", "Kuch"], "answer": 1},
    {"question": "24. Elektr toki nima oqimi?", "options": ["Protonlar", "Elektronlar", "Neytronlar"], "answer": 1},
    {"question": "25. Ovoz balandligi nimaga bog‘liq?", "options": ["Amplituda", "Chastota", "To‘lqin uzunligi"], "answer": 0},
    {"question": "26. Quyosh energiyasi qaysi to‘lqin turi bilan keladi?", "options": ["Mexanik", "Elektromagnit", "Tovush"], "answer": 1},
    {"question": "27. Kuch birligi?", "options": ["Vatt", "Nyuton", "Joul"], "answer": 1},
    {"question": "28. Ish birligi?", "options": ["Joul", "Vatt", "Amper"], "answer": 0},
    {"question": "29. Nyutonning uchinchi qonuni nimani aytadi?", "options": ["Harakat", "Ta’sir-qarshi ta’sir", "Gravitatsiya"], "answer": 1},
    {"question": "30. Quvvat formulasi?", "options": ["P=W/t", "P=Fv", "P=mv"], "answer": 0}
]

user_data = {}

async def is_subscribed(user_id):
    try:
        member = await bot.get_chat_member(CHANNEL_USERNAME, user_id)
        return member.status != 'left'
    except:
        return False

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    if await is_subscribed(message.from_user.id):
        await message.answer("✅ Siz kanalga obuna bo‘lgansiz! Testni boshlash uchun /test buyrug‘ini bosing.")
    else:
        await message.answer(f"❌ Testni yechish uchun avval kanalga obuna bo‘ling: {CHANNEL_USERNAME}")

@dp.message_handler(commands=['test'])
async def start_test(message: types.Message):
    if not await is_subscribed(message.from_user.id):
        await message.answer(f"❌ Avval kanalga obuna bo‘ling: {CHANNEL_USERNAME}")
        return

    user_data[message.from_user.id] = {"score": 0, "index": 0}
    await send_question(message.from_user.id)

async def send_question(user_id):
    idx = user_data[user_id]["index"]
    if idx < len(questions):
        q = questions[idx]
        keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
        for opt in q["options"]:
            keyboard.add(opt)
        await bot.send_message(user_id, q["question"], reply_markup=keyboard)
    else:
        score = user_data[user_id]["score"]
        await bot.send_message(user_id, f"🏆 Test yakunlandi!\nSizning natijangiz: {score}/{len(questions)}", reply_markup=types.ReplyKeyboardRemove())

@dp.message_handler()
async def handle_answer(message: types.Message):
    user_id = message.from_user.id
    if user_id not in user_data:
        return

    idx = user_data[user_id]["index"]
    correct_idx = questions[idx]["answer"]
    if message.text == questions[idx]["options"][correct_idx]:
        user_data[user_id]["score"] += 1

    user_data[user_id]["index"] += 1
    await send_question(user_id)

if __name__ == '__main__':
    asyncio.run(dp.start_polling())