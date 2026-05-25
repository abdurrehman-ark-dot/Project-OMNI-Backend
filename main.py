import os
import sqlite3
import requests
from flask import Flask, request, jsonify
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

# 1. Database bananay aur setup karnay ka function
def init_db():
    conn = sqlite3.connect('omni_memory.db')
    c = conn.cursor()
    # Table banayen agar pehle se nahi hai
    c.execute('''CREATE TABLE IF NOT EXISTS chats
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, role TEXT, content TEXT)''')
    
    # System prompt sirf tab add karein jab database bilkul khali ho
    c.execute("SELECT COUNT(*) FROM chats")
    if c.fetchone()[0] == 0:
        c.execute("INSERT INTO chats (role, content) VALUES (?, ?)", 
                  ("system", "You are OMNI, an advanced AI assistant. Your creator is ARK."))
    
    conn.commit()
    conn.close()

# Start hotay hi database ready karega
init_db()

# 2. Database se purani baatein nikalne ka function
def get_chat_history():
    conn = sqlite3.connect('omni_memory.db')
    c = conn.cursor()
    c.execute("SELECT role, content FROM chats")
    rows = c.fetchall()
    conn.close()
    return [{"role": row[0], "content": row[1]} for row in rows]

# 3. Nayi baat ko database mein hamesha kay liye save karne ka function
def save_message(role, content):
    conn = sqlite3.connect('omni_memory.db')
    c = conn.cursor()
    c.execute("INSERT INTO chats (role, content) VALUES (?, ?)", (role, content))
    conn.commit()
    conn.close()

@app.route('/', methods=['GET'])
def root():
    return jsonify({"message": "Project OMNI - Now with Permanent SQLite Brain!"})

@app.route('/chat', methods=['GET'])
def chat():
    user_prompt = request.args.get('prompt')
    if not user_prompt:
        return jsonify({"error": "Prompt missing!"})
    
    # User ki baat Database mein save ki
    save_message("user", user_prompt)
    
    # AI ko bhejne kay liye saari history load ki
    chat_history = get_chat_history()
    
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"}
    payload = {"model": "llama-3.1-8b-instant", "messages": chat_history}
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        response_data = response.json()
        
        if response.status_code != 200:
            return jsonify({"status": "failed", "error": response_data})
            
        ai_response = response_data['choices'][0]['message']['content']
        
        # AI ka jawab bhi Database mein save kar liya
        save_message("assistant", ai_response)
        
        return jsonify({"prompt": user_prompt, "response": ai_response})
    
    except Exception as e:
        return jsonify({"system_error": str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)

