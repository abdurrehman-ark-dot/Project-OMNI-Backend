import requests
import json
import time

# === YAHAN APNI NAYI GEMINI API KEY DALEIN ===
API_KEY = "AIzaSyCE9QRlH8yD8LeCj7SCiggZ8QJgKX7kbog"

def ask_expert(role_prompt, user_query):
    # Hum Google ka direct REST API endpoint use kar rahay hain
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"
    headers = {'Content-Type': 'application/json'}
    
    # AI ko uska role aur task samjhana
    combined_prompt = f"System Role: {role_prompt}\n\nUser Query: {user_query}"
    
    data = {
        "contents": [{"parts": [{"text": combined_prompt}]}]
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        if response.status_code == 200:
            result = response.json()
            return result['candidates'][0]['content']['parts'][0]['text']
        else:
            return f"[API Error: {response.status_code} - Shayad Key theek nahi dali]"
    except Exception as e:
        return f"[Connection Error: System Offline]"

print("\n==================================================")
print("    [+] ARK'S MULTI-AGENT SUPER AI (GEMINI) [+]")
print("==================================================\n")

user_prompt = input("Apna sawal likhein: ")
print("\n[!] Initializing Agentic Workflow...\n")

# Expert 1: Logical & Factual Thinker
print("[*] Activating Expert 1 (The Logical Analyst)...")
role_1 = "Aap ek highly logical aur factual data analyst hain. Sawal ka bilkul to-the-point aur accurate jawab dain."
ans_1 = ask_expert(role_1, user_prompt)
print("    -> Expert 1 ne data extract kar liya.")

# Expert 2: Creative & Deep Thinker
print("[*] Activating Expert 2 (The Deep Thinker)...")
role_2 = "Aap ek deep thinker hain. Sawal ke background, history aur hidden details ko explain karein."
ans_2 = ask_expert(role_2, user_prompt)
print("    -> Expert 2 ne details gather kar li hain.")

print("\n[================================================]")
print("   [+] COMMENCING MASTER VERIFICATION PHASE [+]")
print("[================================================]\n")

# Master Verifier
master_role = """
Aap The Ultimate AI Verifier hain. Aapke paas ek hi sawal ke do alag angles se jawabat aaye hain.
In dono ko carefully read karein. Inki best information ko combine karein, koi contradiction ho to usay theek karein, aur ek aasan, perfect aur complete human-friendly answer tayar karein.
"""

final_prompt = f"Sawal: {user_prompt}\n\nExpert 1's Data: {ans_1}\n\nExpert 2's Data: {ans_2}"

print("[*] Master AI is verifying and combining data...")
final_answer = ask_expert(master_role, final_prompt)

print("\n\n================= ULTIMATE ANSWER =================\n")
print(final_answer)
print("\n===================================================\n")
