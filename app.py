from flask import Flask, request, jsonify, render_template, redirect, url_for
from modules.preprocessor import preprocess_text
from modules.classifier import classify_text
from modules.alert import check_alert
from modules.database import init_db, log_result, get_history

app = Flask(__name__)
app.secret_key = 'mhs_secret_key_2025'

# Initialize database on startup
with app.app_context():
    init_db()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    if not data or not data.get('text', '').strip():
        return jsonify({'error': 'Please enter some text.'}), 400

    raw_text = data['text'].strip()
    if len(raw_text) < 10:
        return jsonify({'error': 'Please enter at least 10 characters.'}), 400

    # Process
    clean_text = preprocess_text(raw_text)
    emotion, confidence, scores = classify_text(clean_text)
    alert = check_alert(emotion, confidence)

    # Save to DB
    log_result(raw_text, emotion, confidence, alert['level'])

    return jsonify({
        'emotion': emotion,
        'confidence': round(confidence * 100, 1),
        'scores': {k: round(v * 100, 1) for k, v in scores.items()},
        'alert': alert,
        'clean_text': clean_text[:100]
    })

@app.route('/result')
def result():
    return render_template('result.html')

@app.route('/history')
def history():
    records = get_history()
    return render_template('history.html', records=records)

@app.route('/api/history')
def api_history():
    records = get_history(limit=50)
    return jsonify(records)

if __name__ == '__main__':
    print("\n" + "="*50)
    print("  Mental Health Monitoring System")
    print("  Running at: http://127.0.0.1:5000")
    print("="*50 + "\n")
    app.run(debug=True, port=5000)
