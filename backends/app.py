# backends/app.py
from flask import Flask, request
import os
import socket
import time

app = Flask(__name__)
@app.route("/")
def index():
    host = socket.gethostname()
    port = os.environ.get("PORT","5000")
    # include request id or timestamp for tracing
    body = "Hello world. First time here"
    return {
        "backend": host,
        "port": port,
        "path": request.path,
        "time": time.time(),
	"body": body
    }

if __name__ == "__main__":
    import sys
    port = int(os.getenv("PORT", sys.argv[1] if len(sys.argv)>1 else 5000))
    app.run(host="0.0.0.0", port=port)
