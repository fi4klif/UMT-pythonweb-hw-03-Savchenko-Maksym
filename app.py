from flask import Flask, render_template, request, redirect, url_for, abort
from datetime import datetime
import json
from pathlib import Path

app = Flask(__name__, static_folder='static', template_folder='templates')

STORAGE_DIR = Path('storage')
DATA_FILE = STORAGE_DIR / 'data.json'

def ensure_storage():
    STORAGE_DIR.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.write_text('{}', encoding='utf-8')

def load_messages():
    ensure_storage()
    try:
        with DATA_FILE.open('r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return {}

def save_message(username, message):
    messages = load_messages()
    now = datetime.now().isoformat(sep=' ', timespec='microseconds')
    messages[now] = {
        'username': username,
        'message': message
    }
    with DATA_FILE.open('w', encoding='utf-8') as f:
        json.dump(messages, f, ensure_ascii=False, indent=2)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/message', methods=['GET', 'POST'])
def message_page():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        message = request.form.get('message', '').strip()
        if not username or not message:
            return render_template('message.html', error='Потрібні обидва поля: username і message')
        save_message(username, message)
        return redirect(url_for('read_messages'))
    return render_template('message.html')

@app.route('/read')
def read_messages():
    messages = load_messages()
    sorted_items = sorted(messages.items(), key=lambda item: item[0], reverse=True)
    return render_template('read.html', messages=sorted_items)

@app.errorhandler(404)
def not_found(error):
    return render_template('error.html'), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=True)
