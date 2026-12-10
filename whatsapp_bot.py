# MOON MUFFS BOT - SIMPLE WALA, KOI API KEY NAHI CHAHIYE
# Sirf Telegram Token chahiye jo BotFather se milta hai

import os, requests
from flask import Flask, request, render_template_string

app = Flask(__name__)

# ===== YAHAN SIRF EK CHEEZ DALNI HAI =====
TELEGRAM_TOKEN = os.environ.get("9112966315:AAFOJ_Vkj2taZTwTJYPsZ0uyobsmJUR-l4U")
MY_CHAT_ID = os.environ.get("MY_CHAT_ID", "") # Pehle message ke baad auto pata chal jayega
COMPANY = "MOON MUFFS"

# Bot ki yaad
CONFIG = {
    "bot_name": "Moon Muffs Bot",
    "instructions": "Tu Moon Muffs ka manager hai. Roz subah 9 baje poochna hai: Aaj ka task kya hai? Category kya hai? Phir idea + script bana ke dena hai, aur Metricool me post ke liye ready kar ke dena hai.",
    "website": "https://moonmuffs.com",
    "shop_link": "https://moonmuffs.com/shop"
}

def send_telegram(text, chat_id=None):
    if not TELEGRAM_TOKEN or TELEGRAM_TOKEN.startswith("PASTE"):
        return "Token nahi dala"
    cid = chat_id or MY_CHAT_ID
    if not cid: return "Pehle bot ko Telegram pe /start bhejo"
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    try:
        requests.post(url, json={"chat_id": cid, "text": text})
        return "Bhej diya"
    except Exception as e:
        return str(e)

@app.route("/")
def home():
    return f"""
    <html><body style="background:#0A0A12;color:white;font-family:Arial;padding:20px">
    <h1 style="color:#FFD700">🌙 {COMPANY} - Simple Bot Live ✅</h1>
    <p>Koi API Key Nahi Chahiye | Telegram ✅ | Metricool ✅ | CapCut ✅</p>
    <a href="/chat" style="background:#FF2E63;color:white;padding:10px 20px;text-decoration:none;border-radius:8px">💬 Bot Se Baat Karo</a>
    <a href="/settings" style="background:#00B0FF;color:white;padding:10px 20px;text-decoration:none;border-radius:8px;margin-left:10px">⚙️ Settings + Bot Edit</a>
    <a href="/morning" style="background:#00E676;color:white;padding:10px 20px;text-decoration:none;border-radius:8px;margin-left:10px">📩 Subah Wala Message Bhejo</a>
    <hr><p>Kaise chalega? Bot idea dega -> Tu CapCut me video banayega -> Metricool me daalega -> Wo khud YouTube + Insta pe post kar dega</p>
    </body></html>
    """

@app.route("/chat", methods=["GET", "POST"])
def chat():
    reply = ""
    if request.method == "POST":
        msg = request.form.get("msg", "")
        # Bot idea + script bana ke dega
        reply = f"✅ Samajh gaya Sir! Category: {msg}<br><br><b>Idea:</b> {msg} pe 3 viral ideas:<br>1. {msg} - POV wala funny clip<br>2. {msg} - Reaction wala clip<br>3. {msg} - Cute wala clip<br><br><b>Script:</b> Pehle 3 sec me hook: 'Ye dekh ke hasna mat...' phir clip, akhir me Shop ka link: {CONFIG['shop_link']}<br><br>Ab is script se CapCut me video banao aur Metricool me daal do, wo khud post kar dega."
        send_telegram(f"Task Mil Gaya ✅\nCategory: {msg}\n\nIdea + Script ready hai, /chat pe dekh lo.")
    return f"""
    <html><body style="background:#0A0A12;color:white;font-family:Arial;padding:20px">
    <h2>💬 {CONFIG['bot_name']} Se Baat Karo</h2>
    <form method="POST"><input name="msg" placeholder="Jaise: Aaj Funny hai" style="width:70%;padding:10px" required>
    <button style="background:#FF2E63;color:white;padding:10px 20px;border:none">Bhejo</button></form>
    <p>{reply}</p><a href="/" style="color:#FFD700">Home</a></body></html>
    """

@app.route("/settings", methods=["GET", "POST"])
def settings():
    global CONFIG
    msg = ""
    if request.method == "POST":
        CONFIG["bot_name"] = request.form.get("bot_name", CONFIG["bot_name"])
        CONFIG["instructions"] = request.form.get("instructions", CONFIG["instructions"])
        CONFIG["website"] = request.form.get("website", CONFIG["website"])
        msg = "✅ Save ho gaya!"
    return f"""
    <html><body style="background:#0A0A12;color:white;font-family:Arial;padding:20px">
    <h2>⚙️ Settings + Bot Edit</h2>
    <form method="POST">
    <label>Bot Ka Naam:</label><br><input name="bot_name" value="{CONFIG['bot_name']}" style="width:80%;padding:8px"><br><br>
    <label>Instructions - Bot ko kya karna hai? Apni marzi se likho:</label><br>
    <textarea name="instructions" rows="5" style="width:80%;padding:8px">{CONFIG['instructions']}</textarea><br><br>
    <label>Website:</label><br><input name="website" value="{CONFIG['website']}" style="width:80%;padding:8px"><br><br>
    <button style="background:#00E676;color:white;padding:12px 30px;border:none">Save Karo</button></form>
    <p>{msg}</p><a href="/" style="color:#FFD700">Home</a></body></html>
    """

@app.route("/morning")
def morning():
    send_telegram(f"Assalam-o-Alaikum Sir 🌙\n{CONFIG['bot_name']} hazir hai.\nAaj ka task batayen? Aaj ki category kya hai?")
    return "Morning bhej diya ✅ <a href='/'>Home</a>"

# Telegram se jab tu message bhejega to ye chalega
@app.route("/telegram", methods=["POST"])
def telegram_webhook():
    global MY_CHAT_ID
    data = request.get_json()
    try:
        m = data["message"]
        chat_id = m["chat"]["id"]
        text = m.get("text", "")
        MY_CHAT_ID = str(chat_id)
        if text == "/start":
            send_telegram("Walaikum Assalam Sir! 🌙\nMain Moon Muffs Bot hun.\nAaj ka task batayen? Category kya hai?", chat_id)
        else:
            send_telegram(f"Samajh gaya Sir! Category: {text}\n\nIdea: {text} pe POV wala clip banao.\nScript: 'Ye dekh ke hasna mat...'\n\nCapCut me video banao, Metricool me daal do, wo khud post kar dega. Shop link: {CONFIG['shop_link']}", chat_id)
    except: pass
    return "ok"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
