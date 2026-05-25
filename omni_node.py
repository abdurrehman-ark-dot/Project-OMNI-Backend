import socket
import time
import base64

# Project OMNI - Edge Compute Node (Encrypted)
# Architect: Abd ur Rehman (ARK)

ORCHESTRATOR_IP = '192.168.100.72' 
PORT = 8443
PSK = "ARK_TITANIUM_KEY_2026"

def cipher(text, encrypt=True):
    if not encrypt:
        text = base64.b64decode(text).decode('utf-8')
    result = ''.join(chr(ord(c) ^ ord(k)) for c, k in zip(text, PSK * len(text)))
    if encrypt:
        return base64.b64encode(result.encode()).decode('utf-8')
    return result

def connect_to_mesh():
    print("[*] Booting OMNI Edge Node (Zero-Trust Mode)...")
    time.sleep(1)
    node = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        node.connect((ORCHESTRATOR_IP, PORT))
        
        # Receiving and decrypting handshake
        encrypted_handshake = node.recv(1024).decode('utf-8')
        decrypted_handshake = cipher(encrypted_handshake, encrypt=False)
        print(f"[+] Orchestrator Response (Decrypted): {decrypted_handshake}")
        
        task = "AI_MODEL_TRAINING_CHUNK_01"
        print(f"\n[*] Target Task: {task}")
        
        # Securing data before sending to the network
        encrypted_task = cipher(task)
        print(f"[*] SHIELD ON - Sending Encrypted Payload: {encrypted_task}")
        node.sendall(encrypted_task.encode('utf-8'))
        
        encrypted_response = node.recv(1024).decode('utf-8')
        decrypted_response = cipher(encrypted_response, encrypt=False)
        print(f"[+] Task Verified by Mesh: {decrypted_response}")
        
    except ConnectionRefusedError:
        print("[-] Connection failed.")
    finally:
        node.close()
        print("\n[*] Edge Node disconnected safely.")

if __name__ == "__main__":
    connect_to_mesh()

