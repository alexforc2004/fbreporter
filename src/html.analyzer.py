import requests
from bs4 import BeautifulSoup
from src.utils import print_color, log_error

def analyze_html(target):
    try:
        url = f"http://{target}"
        r = requests.get(url, timeout=5)
        soup = BeautifulSoup(r.text, "html.parser")

        scripts = [s['src'] for s in soup.find_all('script') if s.get('src')]
        forms = soup.find_all('form')
        inputs = soup.find_all('input')
        links = [a['href'] for a in soup.find_all('a', href=True)]

        print_color("\n[●] HTML Structure Analysis:", "blue")

        print_color(f"[+] Scripts: {len(scripts)}", "yellow")
        for s in scripts:
            print(" -", s)

        print_color(f"[+] Forms found: {len(forms)}", "yellow")
        print_color(f"[+] Input fields: {len(inputs)}", "yellow")

        print_color(f"[+] Links: {len(links)}", "yellow")
        for link in links[:10]:
            print(" -", link)

        return {
            "scripts": scripts,
            "forms": len(forms),
            "inputs": len(inputs),
            "links": links
        }

    except Exception as e:
        log_error(f"[HTML Analyzer] {e}")
        print_color("[✘] Error analyzing HTML", "red")
        return None
