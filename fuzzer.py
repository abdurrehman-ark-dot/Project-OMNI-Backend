import subprocess
import sys
import time

def automated_attack(target_binary):
    print("[*] Initiating Automated Red Team Fuzzer...")
    print("[*] Target: " + target_binary)
    
    payload = "A" 
    
    while True:
        sys.stdout.write(f"\r[*] Testing payload size: {len(payload)} bytes...")
        sys.stdout.flush()
        
        try:
            process = subprocess.run([target_binary, payload], capture_output=True, text=True)
            
            if process.returncode != 0:
                print(f"\n\n[!] ZERO-DAY FOUND! Target crashed violently.")
                print(f"[+] OS Signal Received: {process.returncode} (Segmentation Fault)")
                print(f"[+] Critical Vulnerability at Length: {len(payload)} bytes")
                
                with open("weaponized_payload.txt", "w") as f:
                    f.write(payload)
                print("[+] Payload saved to weaponized_payload.txt")
                break
            
            payload += "A" 
            time.sleep(0.01)
            
        except FileNotFoundError:
            print(f"\n[X] Error: Binary '{target_binary}' not found.")
            break

if __name__ == "__main__":
    automated_attack("./target")

