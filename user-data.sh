#!/bin/bash
set -xe
exec > /var/log/user-data.log 2>&1

apt-get update -y
apt-get install -y python3 python3-pip

python3 -m pip install flask

cat <<'EOF' > /home/ubuntu/app.py
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "AWS instance launched by Auto Scaling"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
EOF

nohup python3 /home/ubuntu/app.py > /home/ubuntu/app.log 2>&1 &