from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

@app.route('/save', methods=['POST'])
def save_data():
    try:
        data = request.json.get('data')
        if not data:
            return jsonify({'status': 'error', 'message': 'No data provided'})
        
        with open('data.txt', 'a', encoding='utf-8') as f:
            f.write(data + '\n')
        return jsonify({'status': 'success', 'message': 'Data saved successfully'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

@app.route('/load', methods=['GET'])
def load_data():
    try:
        if os.path.exists('data.txt'):
            with open('data.txt', 'r', encoding='utf-8') as f:
                content = f.read()
            return jsonify({'status': 'success', 'data': content})
        else:
            return jsonify({'status': 'success', 'data': 'Файл пуст или не существует'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
