import json
import os
from html import escape

import telebot
from telebot import types

CONFIG_FILE = "config.json"
DB_FILE = "data.json"


# ---------- настройки (токен и ID спросим при первом запуске) ----------
def load_config():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    print("Первый запуск. Нужны токен бота и твой Telegram ID.")
    token = input("Токен бота (из @BotFather): ").strip()
    while True:
        admin = input("Твой Telegram ID (из @userinfobot), только цифры: ").strip()
        if admin.isdigit():
            break
        print("Нужны только цифры, попробуй ещё раз.")
    cfg = {"token": token, "admins": [int(admin)]}
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(cfg, f)
    print("Сохранено в config.json. Чтобы поменять, удали этот файл.")
    return cfg


CFG = load_config()
ADMINS = CFG["admins"]
bot = telebot.TeleBot(CFG["token"], parse_mode="HTML")

LANGS = {"ru": "🇷🇺 Русский", "kz": "🇰🇿 Қазақша", "ky": "🇰🇬 Кыргызча"}
BANKS = {"kaspi": "Kaspi", "obank": "O! Bank", "mbank": "MBank"}
PLATS = [("a32", "📱 Android 32-bit"), ("a64", "📱 Android 64-bit")]

T = {
    "ru": {
        "hello": "Привет! Добро пожаловать в <b>ALI SOFT SHOP</b> 👋",
        "catalog": "🛍 Каталог",
        "language": "🌐 Язык",
        "empty": "Каталог пока пуст. Загляните позже 🙂",
        "choose_lang": "Выбери язык:",
        "lang_set": "Язык изменён ✅",
        "price": "Цена",
        "back": "⬅️ Назад",
        "list_title": "Выбери товар:",
        "not_found": "Товар не найден",
        "no_file": "Файл пока не прикреплён",
        "buy": "💳 Оплатить",
        "choose_bank": "Выбери способ оплаты:",
        "pay_info": "💳 Оплата: <b>{name}</b>\nСумма: <b>{price}</b>\n\nРеквизиты {bank}:\n<code>{req}</code>\n\nПосле оплаты нажми «Я оплатил» и пришли чек (скриншот).",
        "i_paid": "✅ Я оплатил",
        "send_receipt": "Отправь скриншот чека:",
        "need_photo": "Отправь фото или скриншот чека:",
        "receipt_sent": "Чек отправлен. Ждите подтверждения от админа ⏳",
        "paid_ok": "✅ Оплата подтверждена! Вот твой файл:",
        "paid_no": "❌ Оплата не подтверждена. Напиши админу.",
        "no_requisites": "Реквизиты этого банка пока не добавлены",
        "choose_platform": "Выбери версию для своего телефона (32 или 64 бит):",
    },
    "kz": {
        "hello": "Сәлем! <b>ALI SOFT SHOP</b> дүкеніне қош келдіңіз 👋",
        "catalog": "🛍 Каталог",
        "language": "🌐 Тіл",
        "empty": "Каталог әзірге бос. Кейінірек кіріңіз 🙂",
        "choose_lang": "Тілді таңдаңыз:",
        "lang_set": "Тіл өзгертілді ✅",
        "price": "Бағасы",
        "back": "⬅️ Артқа",
        "list_title": "Тауарды таңдаңыз:",
        "not_found": "Тауар табылмады",
        "no_file": "Файл әзірге тіркелмеген",
        "buy": "💳 Төлеу",
        "choose_bank": "Төлем әдісін таңдаңыз:",
        "pay_info": "💳 Төлем: <b>{name}</b>\nСомасы: <b>{price}</b>\n\n{bank} деректемелері:\n<code>{req}</code>\n\nТөлегеннен кейін «Мен төледім» батырмасын басып, чекті (скриншот) жіберіңіз.",
        "i_paid": "✅ Мен төледім",
        "send_receipt": "Чектің скриншотын жіберіңіз:",
        "need_photo": "Чектің фотосын (скриншотын) жіберіңіз:",
        "receipt_sent": "Чек жіберілді. Админ тексергенше күтіңіз ⏳",
        "paid_ok": "✅ Төлем расталды! Міне, сіздің файлыңыз:",
        "paid_no": "❌ Төлем расталмады. Админге жазыңыз.",
        "no_requisites": "Бұл банктің деректемелері әлі қосылмаған",
        "choose_platform": "Телефоныңызға сәйкес нұсқаны таңдаңыз (32 немесе 64 бит):",
    },
    "ky": {
        "hello": "Салам! <b>ALI SOFT SHOP</b> дүкөнүнө кош келиңиз 👋",
        "catalog": "🛍 Каталог",
        "language": "🌐 Тил",
        "empty": "Каталог азырынча бош. Кийинчерээк кириңиз 🙂",
        "choose_lang": "Тилди тандаңыз:",
        "lang_set": "Тил өзгөртүлдү ✅",
        "price": "Баасы",
        "back": "⬅️ Артка",
        "list_title": "Товарды тандаңыз:",
        "not_found": "Товар табылган жок",
        "no_file": "Файл азырынча тиркелген эмес",
        "buy": "💳 Төлөө",
        "choose_bank": "Төлөө ыкмасын тандаңыз:",
        "pay_info": "💳 Төлөм: <b>{name}</b>\nСумма: <b>{price}</b>\n\n{bank} реквизиттери:\n<code>{req}</code>\n\nТөлөгөндөн кийин «Мен төлөдүм» баскычын басып, чекти (скриншот) жибериңиз.",
        "i_paid": "✅ Мен төлөдүм",
        "send_receipt": "Чектин скриншотун жибериңиз:",
        "need_photo": "Чектин сүрөтүн (скриншотун) жибериңиз:",
        "receipt_sent": "Чек жөнөтүлдү. Админ текшергенче күтүңүз ⏳",
        "paid_ok": "✅ Төлөм тастыкталды! Мына сиздин файл:",
        "paid_no": "❌ Төлөм тастыкталган жок. Админге жазыңыз.",
        "no_requisites": "Бул банктын реквизиттери азырынча кошула элек",
        "choose_platform": "Телефонуңузга ылайыктуу версияны тандаңыз (32 же 64 бит):",
    },
}

CATALOG_BTNS = {T[l]["catalog"] for l in T}
LANG_BTNS = {T[l]["language"] for l in T}


# ---------- хранилище ----------
def load():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"users": {}, "products": [], "next_id": 1}


def save(db):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, indent=2)


def get_lang(uid):
    lang = load()["users"].get(str(uid), "ru")
    return lang if lang in T else "ru"


def set_lang(uid, lang):
    db = load()
    db["users"][str(uid)] = lang
    save(db)


def tr(uid, key):
    return T[get_lang(uid)][key]


def is_admin(uid):
    return uid in ADMINS


def find_product(db, pid):
    for p in db["products"]:
        if p["id"] == pid:
            return p
    return None


def send_obj(chat, f):
    ft = f.get("type", "document")
    cap = escape(f["caption"]) if f.get("caption") else None
    if ft == "photo":
        bot.send_photo(chat, f["id"], caption=cap)
    elif ft == "video":
        bot.send_video(chat, f["id"], caption=cap)
    else:
        bot.send_document(chat, f["id"], caption=cap)


# ---------- клавиатуры ----------
def main_menu(uid):
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row(tr(uid, "catalog"), tr(uid, "language"))
    return kb


def lang_kb():
    kb = types.InlineKeyboardMarkup()
    for code, name in LANGS.items():
        kb.add(types.InlineKeyboardButton(name, callback_data="lang:" + code))
    return kb


def catalog_kb(db):
    kb = types.InlineKeyboardMarkup()
    for p in db["products"]:
        kb.add(types.InlineKeyboardButton(
            f"{p['name']} — {p['price']}", callback_data=f"p:{p['id']}"))
    return kb


# ---------- покупатель: старт, язык, каталог ----------
@bot.message_handler(commands=["start"])
def start(m):
    uid = m.from_user.id
    if str(uid) not in load()["users"]:
        text = "\n".join(T[l]["hello"] for l in ("ru", "kz", "ky"))
        bot.send_message(
            m.chat.id,
            text + "\n\n🌐 Выбери язык / Тілді таңдаңыз / Тилди тандаңыз:",
            reply_markup=lang_kb())
    else:
        bot.send_message(m.chat.id, tr(uid, "hello"), reply_markup=main_menu(uid))


@bot.message_handler(commands=["lang"])
def lang_cmd(m):
    bot.send_message(m.chat.id, tr(m.from_user.id, "choose_lang"), reply_markup=lang_kb())


@bot.message_handler(func=lambda m: m.text in LANG_BTNS)
def lang_btn(m):
    lang_cmd(m)


@bot.callback_query_handler(func=lambda c: c.data.startswith("lang:"))
def on_lang(c):
    lang = c.data.split(":")[1]
    uid = c.from_user.id
    set_lang(uid, lang)
    bot.answer_callback_query(c.id, T[lang]["lang_set"])
    bot.send_message(c.message.chat.id, T[lang]["hello"], reply_markup=main_menu(uid))


def show_catalog(chat_id, uid, message_id=None):
    db = load()
    if not db["products"]:
        bot.send_message(chat_id, tr(uid, "empty"))
        return
    text = tr(uid, "list_title")
    if message_id:
        bot.edit_message_text(text, chat_id, message_id, reply_markup=catalog_kb(db))
    else:
        bot.send_message(chat_id, text, reply_markup=catalog_kb(db))


@bot.message_handler(commands=["catalog"])
def catalog_cmd(m):
    show_catalog(m.chat.id, m.from_user.id)


@bot.message_handler(func=lambda m: m.text in CATALOG_BTNS)
def catalog_btn(m):
    show_catalog(m.chat.id, m.from_user.id)


@bot.callback_query_handler(func=lambda c: c.data.startswith("p:"))
def on_product(c):
    uid = c.from_user.id
    p = find_product(load(), int(c.data.split(":")[1]))
    if not p:
        bot.answer_callback_query(c.id, tr(uid, "not_found"))
        return
    text = (f"<b>{escape(p['name'])}</b>\n{tr(uid, 'price')}: {escape(p['price'])}"
            f"\n\n{escape(p['desc'])}")
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton(tr(uid, "buy"), callback_data=f"buy:{p['id']}"))
    kb.add(types.InlineKeyboardButton(tr(uid, "back"), callback_data="back"))
    bot.edit_message_text(text, c.message.chat.id, c.message.message_id, reply_markup=kb)
    bot.answer_callback_query(c.id)


@bot.callback_query_handler(func=lambda c: c.data == "back")
def on_back(c):
    show_catalog(c.message.chat.id, c.from_user.id, c.message.message_id)
    bot.answer_callback_query(c.id)


# ---------- покупатель: оплата ----------
@bot.callback_query_handler(func=lambda c: c.data.startswith("buy:"))
def on_buy(c):
    uid = c.from_user.id
    pid = c.data.split(":")[1]
    kb = types.InlineKeyboardMarkup()
    for code, name in BANKS.items():
        kb.add(types.InlineKeyboardButton(name, callback_data=f"bank:{pid}:{code}"))
    kb.add(types.InlineKeyboardButton(tr(uid, "back"), callback_data=f"p:{pid}"))
    bot.edit_message_text(tr(uid, "choose_bank"), c.message.chat.id,
                          c.message.message_id, reply_markup=kb)
    bot.answer_callback_query(c.id)


@bot.callback_query_handler(func=lambda c: c.data.startswith("bank:"))
def on_bank(c):
    uid = c.from_user.id
    _, pid, code = c.data.split(":")
    db = load()
    p = find_product(db, int(pid))
    req = db.get("pay", {}).get(code)
    if not p:
        bot.answer_callback_query(c.id, tr(uid, "not_found"))
        return
    if not req:
        bot.answer_callback_query(c.id, tr(uid, "no_requisites"), show_alert=True)
        return
    text = tr(uid, "pay_info").format(
        name=escape(p["name"]), price=escape(p["price"]),
        bank=BANKS[code], req=escape(req))
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton(tr(uid, "i_paid"), callback_data=f"paid:{pid}:{code}"))
    kb.add(types.InlineKeyboardButton(tr(uid, "back"), callback_data=f"buy:{pid}"))
    bot.edit_message_text(text, c.message.chat.id, c.message.message_id, reply_markup=kb)
    bot.answer_callback_query(c.id)


@bot.callback_query_handler(func=lambda c: c.data.startswith("paid:"))
def on_paid(c):
    uid = c.from_user.id
    _, pid, code = c.data.split(":")
    msg = bot.send_message(c.message.chat.id, tr(uid, "send_receipt"))
    bot.register_next_step_handler(msg, got_receipt, int(pid), code)
    bot.answer_callback_query(c.id)


def got_receipt(m, pid, code):
    uid = m.from_user.id
    if m.content_type == "text" and m.text.startswith("/"):
        return
    if m.content_type not in ("photo", "document"):
        msg = bot.send_message(m.chat.id, tr(uid, "need_photo"))
        bot.register_next_step_handler(msg, got_receipt, pid, code)
        return
    p = find_product(load(), pid)
    if not p:
        return
    u = m.from_user
    who = escape(f"@{u.username}" if u.username else u.first_name)
    caption = (f"💰 Новая оплата\nТовар: {escape(p['name'])} ({escape(p['price'])})\n"
               f"Банк: {BANKS[code]}\nПокупатель: {who} (ID {uid})")
    kb = types.InlineKeyboardMarkup()
    kb.row(types.InlineKeyboardButton("✅ Подтвердить", callback_data=f"ok:{pid}:{uid}"),
           types.InlineKeyboardButton("❌ Отклонить", callback_data=f"no:{pid}:{uid}"))
    for a in ADMINS:
        try:
            if m.content_type == "photo":
                bot.send_photo(a, m.photo[-1].file_id, caption=caption, reply_markup=kb)
            else:
                bot.send_document(a, m.document.file_id, caption=caption, reply_markup=kb)
        except Exception as e:
            print("admin send error:", e)
    bot.send_message(m.chat.id, tr(uid, "receipt_sent"))


def send_product_file(chat, p):
    send_files_only(chat, p)
    t = p.get("tutor")
    if t:
        if t.get("text"):
            bot.send_message(chat, escape(t["text"]))
        else:
            send_obj(chat, t)


def send_files_only(chat, p):
    db = load()
    key = f"{chat}:{p['id']}"
    if key not in db.setdefault("paid", []):
        db["paid"].append(key)
        save(db)
    kb = types.InlineKeyboardMarkup()
    for plat, label in PLATS:
        if p.get(plat):
            kb.add(types.InlineKeyboardButton(label, callback_data=f"dl:{p['id']}:{plat}"))
    if kb.keyboard:
        bot.send_message(chat, T[get_lang(chat)]["choose_platform"], reply_markup=kb)
    elif p.get("file_id"):
        send_obj(chat, {"id": p["file_id"], "type": p.get("file_type")})
    else:
        bot.send_message(chat, T[get_lang(chat)]["no_file"])


@bot.callback_query_handler(func=lambda c: c.data.startswith(("ok:", "no:")))
def on_decision(c):
    if not is_admin(c.from_user.id):
        bot.answer_callback_query(c.id)
        return
    action, pid, buyer = c.data.split(":")
    buyer = int(buyer)
    p = find_product(load(), int(pid))
    lang = get_lang(buyer)
    if action == "ok":
        bot.send_message(buyer, T[lang]["paid_ok"])
        if p:
            send_product_file(buyer, p)
        else:
            bot.send_message(buyer, T[lang]["not_found"])
        status = "✅ Подтверждено, файл отправлен"
    else:
        bot.send_message(buyer, T[lang]["paid_no"])
        status = "❌ Отклонено"
    bot.edit_message_reply_markup(c.message.chat.id, c.message.message_id, reply_markup=None)
    bot.send_message(c.message.chat.id, status)
    bot.answer_callback_query(c.id)


@bot.callback_query_handler(func=lambda c: c.data.startswith("dl:"))
def on_dl(c):
    uid = c.from_user.id
    _, pid, plat = c.data.split(":")
    db = load()
    p = find_product(db, int(pid))
    if not p or not p.get(plat):
        bot.answer_callback_query(c.id, tr(uid, "no_file"), show_alert=True)
        return
    if f"{uid}:{pid}" not in db.get("paid", []) and not is_admin(uid):
        bot.answer_callback_query(c.id, "🔒", show_alert=True)
        return
    send_obj(c.message.chat.id, p[plat])
    bot.answer_callback_query(c.id)


# ---------- админка ----------
def cancelled(m):
    t = (m.text or "").strip().lower()
    if t in ("cancel", "/cancel", "отмена") or t.startswith("/"):
        bot.send_message(m.chat.id, "❌ Отменено")
        return True
    return False


@bot.message_handler(commands=["admin"])
def admin(m):
    if not is_admin(m.from_user.id):
        return
    bot.send_message(
        m.chat.id,
        "🛠 <b>Админ-панель</b>\n\n"
        "/add — добавить товар\n"
        "/list — список товаров с номерами\n"
        "/del 1 — удалить товар №1\n"
        "/set32 1 — файл Android 32-bit для товара №1\n"
        "/set64 1 — файл Android 64-bit для товара №1\n"
        "/setfile 1 — один общий файл (без выбора версии)\n"
        "/settutor 1 — инструкция (текст, видео, фото), придёт после оплаты\n"
        "/setpay kaspi реквизиты — реквизиты (kaspi, obank, mbank)\n"
        "/cancel — отмена",
    )


@bot.message_handler(commands=["list"])
def list_cmd(m):
    if not is_admin(m.from_user.id):
        return
    db = load()
    if not db["products"]:
        bot.send_message(m.chat.id, "Пусто")
        return
    lines = []
    for p in db["products"]:
        marks = ("32✅ " if p.get("a32") else "32❌ ") + ("64✅" if p.get("a64") else "64❌")
        lines.append(f"{p['id']}. {p['name']} — {p['price']}  [{marks}]")
    bot.send_message(m.chat.id, escape("\n".join(lines)))


@bot.message_handler(commands=["add"])
def add(m):
    if not is_admin(m.from_user.id):
        return
    msg = bot.send_message(m.chat.id, "Название товара?")
    bot.register_next_step_handler(msg, add_name)


def add_name(m):
    if cancelled(m):
        return
    name = m.text
    msg = bot.send_message(m.chat.id, "Цена?")
    bot.register_next_step_handler(msg, add_price, name)


def add_price(m, name):
    if cancelled(m):
        return
    price = m.text
    msg = bot.send_message(m.chat.id, "Описание?")
    bot.register_next_step_handler(msg, add_desc, name, price)


def add_desc(m, name, price):
    if cancelled(m):
        return
    db = load()
    pid = db["next_id"]
    db["next_id"] += 1
    db["products"].append({"id": pid, "name": name, "price": price,
                           "desc": m.text, "file_id": None, "file_type": None})
    save(db)
    bot.send_message(
        m.chat.id,
        f"✅ Добавлен, №{pid}\nФайлы: /set32 {pid} и /set64 {pid}")


@bot.message_handler(commands=["del"])
def delete(m):
    if not is_admin(m.from_user.id):
        return
    parts = m.text.split()
    if len(parts) != 2 or not parts[1].isdigit():
        bot.send_message(m.chat.id, "Формат: /del 1")
        return
    db = load()
    pid = int(parts[1])
    if not find_product(db, pid):
        bot.send_message(m.chat.id, "Нет такого товара")
        return
    db["products"] = [p for p in db["products"] if p["id"] != pid]
    save(db)
    bot.send_message(m.chat.id, "🗑 Удалён")


def file_command(m, plat, title):
    if not is_admin(m.from_user.id):
        return
    parts = m.text.split()
    cmd = parts[0].lstrip("/").split("@")[0]
    if len(parts) != 2 or not parts[1].isdigit():
        bot.send_message(m.chat.id, f"Формат: /{cmd} 1")
        return
    pid = int(parts[1])
    if not find_product(load(), pid):
        bot.send_message(m.chat.id, "Нет такого товара")
        return
    msg = bot.send_message(m.chat.id, f"Отправь файл ({title}) как документ")
    bot.register_next_step_handler(msg, file_got, pid, plat)


def file_got(m, pid, plat):
    if m.content_type == "text" and cancelled(m):
        return
    if m.content_type == "document":
        fid, ft = m.document.file_id, "document"
    elif m.content_type == "photo":
        fid, ft = m.photo[-1].file_id, "photo"
    elif m.content_type == "video":
        fid, ft = m.video.file_id, "video"
    else:
        bot.send_message(m.chat.id, "Нужен файл. Попробуй команду ещё раз")
        return
    db = load()
    p = find_product(db, pid)
    if not p:
        return
    if plat == "main":
        p["file_id"], p["file_type"] = fid, ft
    else:
        p[plat] = {"id": fid, "type": ft}
    save(db)
    bot.send_message(m.chat.id, "✅ Файл прикреплён")


@bot.message_handler(commands=["set32"])
def set32(m):
    file_command(m, "a32", "Android 32-bit")


@bot.message_handler(commands=["set64"])
def set64(m):
    file_command(m, "a64", "Android 64-bit")


@bot.message_handler(commands=["setfile"])
def setfile(m):
    file_command(m, "main", "общий")


@bot.message_handler(commands=["setpay"])
def setpay(m):
    if not is_admin(m.from_user.id):
        return
    parts = m.text.split(maxsplit=2)
    if len(parts) < 3 or parts[1] not in BANKS:
        bot.send_message(
            m.chat.id,
            "Формат:\n/setpay kaspi номер и имя\n/setpay obank номер и имя\n"
            "/setpay mbank номер и имя")
        return
    db = load()
    db.setdefault("pay", {})[parts[1]] = parts[2]
    save(db)
    bot.send_message(m.chat.id, "✅ Реквизиты сохранены")


@bot.message_handler(commands=["settutor"])
def settutor(m):
    if not is_admin(m.from_user.id):
        return
    parts = m.text.split()
    if len(parts) != 2 or not parts[1].isdigit():
        bot.send_message(m.chat.id, "Формат: /settutor 1")
        return
    pid = int(parts[1])
    if not find_product(load(), pid):
        bot.send_message(m.chat.id, "Нет такого товара")
        return
    msg = bot.send_message(
        m.chat.id, "Отправь инструкцию: текст, видео, фото или файл (можно с подписью)")
    bot.register_next_step_handler(msg, tutor_got, pid)


def tutor_got(m, pid):
    if m.content_type == "text" and cancelled(m):
        return
    cap = m.caption
    if m.content_type == "text":
        t = {"text": m.text}
    elif m.content_type == "video":
        t = {"id": m.video.file_id, "type": "video", "caption": cap}
    elif m.content_type == "photo":
        t = {"id": m.photo[-1].file_id, "type": "photo", "caption": cap}
    elif m.content_type == "document":
        t = {"id": m.document.file_id, "type": "document", "caption": cap}
    else:
        bot.send_message(m.chat.id, "Нужен текст, видео, фото или файл. Попробуй ещё раз")
        return
    db = load()
    p = find_product(db, pid)
    if p:
        p["tutor"] = t
        save(db)
        bot.send_message(m.chat.id, "✅ Инструкция сохранена")


@bot.message_handler(commands=["cancel"])
def cancel(m):
    bot.send_message(m.chat.id, "❌ Отменено")


if __name__ == "__main__":
    print("Бот запущен")
    bot.infinity_polling(skip_pending=True)
