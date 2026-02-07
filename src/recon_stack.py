import requests
import subprocess
from src.utils import print_color, log_error

def analyze_stack(target):
    print_color("\n[●] Analyzing server stack & headers...", "blue")
    headers = {}
    techs = []

    try:
        r = requests.get(f"http://{target}", timeout=5)
        headers = r.headers

        print_color("[✔] HTTP Headers Found:", "green")
        for key, val in headers.items():
            print(f" - {key}: {val}")

    except Exception as e:
        log_error(f"[ReconStack] Header check error: {e}")
        print_color("[✘] Could not retrieve headers", "red")

    try:
        print_color("\n[●] Running whatweb...", "blue")
        result = subprocess.run(["whatweb", target], capture_output=True, text=True)
        print(result.stdout.strip())
        techs = result.stdout.strip().split(", ")
    except Exception as e:
        log_error(f"[ReconStack] WhatWeb error: {e}")
        print_color("[✘] whatweb not found or failed", "red")

    return {
        "headers": headers,
        "techs": techs
    }
