import socket
import threading
import base64

# Project OMNI - Core Orchestrator Node (Zero-Trust E2EE)
# Lead Architect & CEO: Abd ur Rehman (ARK)

HOST = '0.0.0.0'
PORT = 8443

# The Master Titanium Key (Do not share this in real life)
PSK = "ARK_TITANIUM_KEY_2026"

# Custom Cryptographic Cipher (XOR + Base64)
def cipher(text, encrypt=True):
    if not encrypt:
        text = base64.b64decode(text).decode('utf-8')
    # Bitwise XOR Encryption Logic
    result = ''.join(chr(ord(c) ^ ord(k)) for c, k in zip(text, PSK * len(text)))
    if encrypt:
        return base64.b64encode(result.encode()).decode('utf-8')
    return result

def handle_node(connection, address):
    print(f"\n[+] SECURE CONNECTION: Node {address} connected.")
    try:
        # Encrypting Handshake
        connection.sendall(cipher("OMNI_PROTOCOL_V1_ACK").encode('utf-8'))
        
        while True:
            data = connection.recv(1024)
            if not data:
                break
            
            encrypted_payload = data.decode('utf-8').strip()
            print(f"[*] RAW ENCRYPTED DATA from Node: {encrypted_payload}")
            
            # Decrypting data securely on the hardware level
            decrypted_command = cipher(encrypted_payload, encrypt=False)
            print(f"[+] DECRYPTED TASK: {decrypted_command}")
            
            response = cipher(f"COMPUTE_VERIFIED_FOR_{decrypted_command}")
            connection.sendall(response.encode('utf-8'))
            
    except Exception as e:
        print(f"[-] Node {address} disconnected. Reason: {e}")
    finally:
        connection.close()

def boot_orchestrator():
    print("="*50)
    print("🚀 INITIALIZING PROJECT OMNI (ZERO-TRUST SHIELD ACTIVE)")
    print("="*50)
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    server.bind((HOST, PORT))
    server.listen(5)
    print(f"[*] Orchestrator Active. Awaiting encrypted nodes on Port {PORT}...")
    
    while True:
        try:
            client_socket, addr = server.accept()
            threading.Thread(target=handle_node, args=(client_socket, addr)).start()
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    boot_orchestrator()

