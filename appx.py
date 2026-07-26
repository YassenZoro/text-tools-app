from flask import Flask, render_template, request, jsonify
import re
import json

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

# API Route للتحكم في العمليات السريعة
@app.route('/api/convert', methods=['POST'])
def convert_text():
    data = request.get_json()
    text = data.get('text', '')
    action = data.get('action', '')

    result = text

    if action == 'uppercase':
        result = text.upper()
    elif action == 'lowercase':
        result = text.lower()
    elif action == 'clean_spaces':
        result = re.sub(' +', ' ', text).strip()
    elif action == 'slugify':
        result = re.sub(r'[^\w\s-]', '', text).strip().lower()
        result = re.sub(r'[-\s]+', '-', result)
    elif action == 'format_json':
        try:
            parsed = json.loads(text)
            result = json.dumps(parsed, indent=4)
        except Exception:
            result = "Invalid JSON format!"

    return jsonify({
        'result': result,
        'word_count': len(text.split()),
        'char_count': len(text)
    })

if __name__ == '__main__':
    app.run(debug=True)