import subprocess
import requests
from datetime import datetime

target = input("Dkhl domain (example.com): ").strip().replace("https://", "").replace("http://", "").replace("/", "")
print("\n[●] Scanning open ports...\n")

nmap_cmd = [r"C:\Program Files (x86)\Nmap\nmap.exe", "-Pn", "-T4", "--top-ports", "1000", target]

result = subprocess.run(nmap_cmd, capture_output=True, text=True)

open_ports = []
for line in result.stdout.splitlines():
    if "/tcp" in line and "open" in line:
        open_ports.append(line)

print("[✔] Open Ports Found:")
for p in open_ports:
    print("  ", p)

print("\n[●] Checking HTTP security headers...\n")

url = "http://" + target
headers_missing = []

try:
    r = requests.get(url, timeout=5)
    headers = r.headers

    checks = [
        "X-Frame-Options",
        "Content-Security-Policy",
        "X-XSS-Protection",
        "Strict-Transport-Security"
    ]

    for h in checks:
        if h not in headers:
            headers_missing.append(h)

except Exception as e:
    print("[✘] Error connecting to site:", e)
    exit()

print("[✔] Missing Headers:")
for h in headers_missing:
    print("  -", h)

# Save report
filename = f"reports/report_{target}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
with open(filename, "w") as f:
    f.write(f"Security Report for {target}\n")
    f.write("="*40 + "\n\n")
    f.write("Open Ports:\n")
    for p in open_ports:
        f.write(p + "\n")
    f.write("\nMissing Security Headers:\n")
    for h in headers_missing:
        f.write(h + "\n")

print(f"\n[✔] Report saved: {filename}")
