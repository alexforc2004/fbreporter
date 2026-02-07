import requests

def check_cve(product, version):
    try:
        url = f"https://cve.circl.lu/api/search/{product}/{version}"
        print(f"[●] Checking CVEs for {product} {version}")
        
        r = requests.get(url, timeout=10)
        data = r.json()

        if not data["results"]:
            print(f"[✔] No CVEs found for {product} {version}")
            return []

        print(f"[!] Found {len(data['results'])} CVEs:")
        for cve in data["results"][:5]:  # Limit to 5 results
            print(f" - {cve['id']}: {cve['summary'][:100]}...")

        return data["results"]

    except Exception as e:
        print(f"[✘] CVE check error: {e}")
        return []
