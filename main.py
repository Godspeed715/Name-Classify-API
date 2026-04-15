from flask import Flask, jsonify
from flask_cors import CORS
import requests
from datetime import datetime, timezone

app = Flask(__name__)

CORS(app)
CORS(app, origins=["*"])

@app.errorhandler(404)
def page_not_found(e):
    return jsonify({'status': 'error', 'message': 'Page Not Found. Check your URL.'}), 404

@app.errorhandler(502)
def site_error(e):
    return jsonify({'status': 'error', 'message': 'Site is Temporarily Down.'}), 502

@app.errorhandler(500)
def server_error(e):
    return jsonify({'status': 'error', 'message': 'Server Error'}), 500

@app.route('/api/classify/', defaults={'name': None})
@app.route('/api/classify/<name>')
def classify(name):
    if name is None:
        return jsonify({'status': 'error', 'message': 'Empty Name (Bad Request)'}), 400

    if name.isdigit():
        return jsonify({'status': 'error', 'message': 'Not a string (Unprocessable Entity)'}), 422

    params = {
        'name': name,
        'country_id': 'NG'
    }

    response = requests.get(f'https://api.genderize.io/', params=params)
    response = response.json()

    if response['gender'] == "null" or response['count'] == 0:
        return jsonify({'status': 'error', 'message': 'No prediction available for the provided name'}), 400

    is_confident = True if response['probability']>=0.7 and response['count']>=100 else False

    result = {
        'status': 'success',
        'data': {
            'name': name,
            'gender': response['gender'],
            'probability': response['probability'],
            'sample_size': response['count'],
            'is_confident': is_confident,
            'processed_at': datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        }

    }
    return jsonify(result)



if __name__ == '__main__':
    app.run(debug=True)

