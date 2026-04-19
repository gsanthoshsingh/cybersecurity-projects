import re

def analyze_logs(file_path):
    failed_logins = {}
    
    with open(file_path, 'r') as file:
        for line in file:
            if "Failed password" in line:
                ip = re.findall(r'[0-9]+(?:\.[0-9]+){3}', line)
                if ip:
                    ip = ip[0]
                    failed_logins[ip] = failed_logins.get(ip, 0) + 1

    print("\n🚨 Suspicious Activity:\n")

    for ip, count in failed_logins.items():
        if count > 3:
            print(f"⚠️ {ip} → {count} failed attempts")

analyze_logs("sample.log")