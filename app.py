from flask import Flask, request
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Webhook Flask berjalan", 200

@app.route('/webhook', methods=['GET', 'POST'])
def webhook():
    if request.method == 'GET':
        return "Halaman webhook aktif. GitHub akan mengakses route ini dengan metode POST.", 200

    os.system("cd /root/web-sekolah && git pull")
    return "Updated", 200

app.run(host='0.0.0.0', port=5000)
