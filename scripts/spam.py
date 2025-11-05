import requests
from concurrent.futures import ThreadPoolExecutor
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def fetch(i):
    try:
        r = requests.get("https://localhost:8443/", verify=False, timeout=10)
        if r.status_code == 200:
            data = r.json()
            print(i, r.status_code, data["port"])
        else:
            print(i, r.status_code, "RATE LIMITED / BLOCKED")
    except Exception as e:
        print(i, "ERROR:", e)

with ThreadPoolExecutor(max_workers=20) as ex:
    for i in range(30):
        ex.submit(fetch, i)
