import requests
import time
import subprocess

UPSTREAM_FILE = "/etc/nginx/conf.d/upstream_leastconn.conf"
BACKENDS = ["127.0.0.1:5001", "127.0.0.1:5002", "127.0.0.1:5003"]
CHECK_INTERVAL = 5  # seconds

def check_backend(url):
    try:
        r = requests.get(f"http://{url}/", timeout=2)
        return r.status_code == 200
    except:
        return False

def update_upstream_file(backend_status):
    lines = []
    with open(UPSTREAM_FILE, "r") as f:
        for line in f:
            for b in backend_status:
                if b in line:
                    # comment out if DOWN
                    if not backend_status[b] and not line.strip().startswith("#"):
                        line = "#" + line
                    # uncomment if UP
                    elif backend_status[b] and line.strip().startswith("#"):
                        line = line.lstrip("#")
            lines.append(line)
    with open(UPSTREAM_FILE, "w") as f:
        f.writelines(lines)
    # reload nginx
    subprocess.run(["sudo", "nginx", "-s", "reload"])

def main():
    backend_status = {b: True for b in BACKENDS}
    while True:
        for b in BACKENDS:
            is_up = check_backend(b)
            if backend_status[b] != is_up:
                backend_status[b] = is_up
                update_upstream_file(backend_status)
                status = "UP" if is_up else "DOWN"
                print(f"{b} is now {status}")
        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    main()
