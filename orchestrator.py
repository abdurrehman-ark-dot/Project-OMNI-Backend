import os
import requests
import telebot

# --- ARCHITECTURE SETUP ---
TELEGRAM_BOT_TOKEN = "8685687742:AAE5zMyLTgvEcXDPW-lAkKq70RAiUcSxch8"
GROQ_API_KEY = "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"

bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)

# --- MEMORY DATABASE ---
user_memory = {}
MAX_MESSAGES = 15 # Increased for deeper context

SYSTEM_PROMPT = {
    "role": "system",
    "content": """You are ARK Super AI, an elite, million-dollar enterprise intelligence. 
    Provide deep, conceptual, factual answers. Always respond in the exact language/script the user uses (e.g., Roman Urdu, English, etc)."""
}

# --- AGENT 1: PROMPT POLISHER (THE MASTERMIND) ---
def polish_image_prompt(raw_prompt):
    """Uses Llama 3.3 to convert a basic idea into a hyper-detailed Midjourney-style prompt."""
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"}
    
    polisher_setup = [
        {"role": "system", "content": "You are an elite AI Image Prompt Engineer. Convert the user's basic idea into a highly detailed, photorealistic, cinematic prompt for an image generator. Use English only. ONLY OUTPUT THE PROMPT, NO EXTRA TEXT."},
        {"role": "user", "content": raw_prompt}
    ]
    
    payload = {"model": "llama-3.3-70b-versatile", "messages": polisher_setup, "temperature": 0.7}
    
    try:
        res = requests.post(url, headers=headers, json=payload, timeout=30).json()
        if 'choices' in res:
            return res['choices'][0]['message']['content'].strip()
    except Exception:
        pass
    return raw_prompt # Fallback to original if polisher fails

# --- AGENT 2: THE ARTIST (POLLINATIONS) ---
def generate_image(prompt):
    encoded_prompt = requests.utils.quote(prompt)
    image_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=1024&height=1024&nologo=true&seed=88"
    try:
        if requests.get(image_url, timeout=60).status_code == 200:
            return image_url
    except Exception:
        pass
    return None

# --- AGENT 3: THE EAR (WHISPER VOICE TO TEXT) ---
def groq_transcribe_audio(file_path):
    url = "https://api.groq.com/openai/v1/audio/transcriptions"
    headers = {"Authorization": f"Bearer {GROQ_API_KEY}"}
    with open(file_path, "rb") as f:
        files = {"file": (file_path, f, "audio/ogg"), "model": (None, "whisper-large-v3-turbo")}
        try:
            res = requests.post(url, headers=headers, files=files, timeout=120).json()
            return res.get('text', "🚨 Error")
        except Exception as e:
            return f"🚨 API Failed: {str(e)}"

# --- AGENT 4: THE BRAIN (LLAMA 3.3 MULTILINGUAL) ---
def groq_direct_inference(chat_id, prompt):
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"}
    
    if chat_id not in user_memory: user_memory[chat_id] = [SYSTEM_PROMPT]
    user_memory[chat_id].append({"role": "user", "content": prompt})
    
    if len(user_memory[chat_id]) > MAX_MESSAGES:
        user_memory[chat_id] = [SYSTEM_PROMPT] + user_memory[chat_id][-(MAX_MESSAGES-1):]
    
    payload = {"model": "llama-3.3-70b-versatile", "messages": user_memory[chat_id], "temperature": 0.6}
    
    try:
        res = requests.post(url, headers=headers, json=payload, timeout=60).json()
        if 'choices' in res:
            reply = res['choices'][0]['message']['content']
            user_memory[chat_id].append({"role": "assistant", "content": reply})
            return reply
    except Exception as e:
        return f"🚨 API Error: {str(e)}"
    return "🚨 Server Busy."

# ================== BOT ROUTING ==================

@bot.message_handler(commands=['start', 'help', 'clear'])
def handle_commands(message):
    if message.text == '/clear':
        user_memory[message.chat.id] = [SYSTEM_PROMPT]
        bot.reply_to(message, "🧹 *Memory Flushed!*", parse_mode="Markdown")
    else:
        bot.reply_to(message, "🚀 *ARK Super AI [MILLION DOLLAR V3]*\nUnstoppable Multi-Agent System Online.", parse_mode="Markdown")

@bot.message_handler(commands=['img'])
def handle_image(message):
    raw_prompt = message.text[5:].strip()
    if not raw_prompt:
        bot.reply_to(message, "❗ Type an idea: `/img a flying car`")
        return

    status = bot.reply_to(message, "🧠 *Agent 1: Polishing your prompt...*", parse_mode="Markdown")
    
    # 1. Polish Prompt secretly
    polished = polish_image_prompt(raw_prompt)
    bot.edit_message_text(f"🎨 *Agent 2: Generating Art...*\n_Polished Prompt:_ `{polished}`", chat_id=message.chat.id, message_id=status.message_id, parse_mode="Markdown")
    
    # 2. Generate Image
    img_url = generate_image(polished)
    
    if img_url:
        bot.send_photo(message.chat.id, img_url, caption=f"🤖 *ARK SUPER AI*\n**Original Idea:** {raw_prompt}", parse_mode="Markdown")
        bot.delete_message(message.chat.id, status.message_id)
    else:
        bot.edit_message_text("🚨 Engine Overloaded.", chat_id=message.chat.id, message_id=status.message_id)

@bot.message_handler(content_types=['voice'])
def handle_voice(message):
    status = bot.reply_to(message, "🎤 *Agent 3: Listening...*", parse_mode="Markdown")
    try:
        file_info = bot.get_file(message.voice.file_id)
        downloaded = bot.download_file(file_info.file_path)
        fname = f"voice_{message.chat.id}.ogg"
        with open(fname, 'wb') as f: f.write(downloaded)
        
        bot.edit_message_text("⚡ Transcribing...", chat_id=message.chat.id, message_id=status.message_id)
        text = groq_transcribe_audio(fname)
        os.remove(fname)
        
        bot.edit_message_text(f"🗣️ *You:* {text}\n\n🧠 *Agent 4: Thinking...*", chat_id=message.chat.id, message_id=status.message_id, parse_mode="Markdown")
        reply = groq_direct_inference(message.chat.id, text)
        bot.edit_message_text(f"🤖 **ARK SUPER AI**\n{'='*40}\n\n{reply}", chat_id=message.chat.id, message_id=status.message_id)
    except Exception as e:
        bot.edit_message_text("🚨 Voice Error.", chat_id=message.chat.id, message_id=status.message_id)

@bot.message_handler(func=lambda msg: not msg.text.startswith('/img'))
def handle_text(message):
    status = bot.reply_to(message, "⚡ Processing...")
    reply = groq_direct_inference(message.chat.id, message.text)
    bot.edit_message_text(f"🤖 **ARK SUPER AI**\n{'='*40}\n\n{reply}", chat_id=message.chat.id, message_id=status.message_id)

if __name__ == "__main__":
    print("🚀 ARK Super AI V3 [Multi-Agent System] is ALIVE!")
    bot.infinity_polling()

