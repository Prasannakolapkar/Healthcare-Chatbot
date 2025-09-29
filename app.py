from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import bot_api

app = Flask(__name__, static_folder='static')
CORS(app)  # enables cross-origin requests (safe for local dev)

@app.route('/chat', methods=['POST'])
def chat():
    payload = request.get_json(force=True)
    message = payload.get('message', '') if payload else ''
    if not message:
        return jsonify({'error': 'no message provided'}), 400

    try:
        reply = bot_api.get_reply(message)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

    return jsonify({'reply': reply})

# Serve the static index.html
@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

if __name__ == '__main__':
    app.run(debug=True)
