import os
import time  # הוספנו את הספרייה של הזמן

FAILED_THRESHOLD = 3
LOG_FILE = "server_access.log"
BLACKLIST_FILE = "blocked_ips.txt"

def scan_logs():
    failed_attempts = {} 
    if not os.path.exists(LOG_FILE): return

    with open(LOG_FILE, "r") as f:
        for line in f:
            if "FAILED_LOGIN" in line:
                ip = line.split(" - ")[0]
                failed_attempts[ip] = failed_attempts.get(ip, 0) + 1
                if failed_attempts[ip] >= FAILED_THRESHOLD:
                    block_ip(ip)

def block_ip(ip):
    already_blocked = []
    if os.path.exists(BLACKLIST_FILE):
        with open(BLACKLIST_FILE, "r") as f:
            already_blocked = f.read().splitlines()

    if ip not in already_blocked:
        with open(BLACKLIST_FILE, "a") as f:
            f.write(f"{ip}\n")
            print(f"[!!!] ALERT: IP {ip} has been BLOCKED!")

# כאן הוספנו לולאה אינסופית
if __name__ == "__main__":
    print("[*] Watchdog is ACTIVE. Scanning every 10 seconds...")
    while True:
        scan_logs()
        time.sleep(10) # מחכה 10 שניות לפני הסריקה הבאה