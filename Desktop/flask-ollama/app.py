from flask import Flask, request, jsonify
from flask_cors import CORS

import subprocess


app = Flask(__name__)
CORS(app)

@app.route('/query', methods=['POST'])
def query_ollama():
    data = request.json
    prompt = data.get('prompt')

    if not prompt:
        return jsonify({"error": "No prompt provided"}), 400

    try:
        # Call Ollama CLI with prompt as positional argument (no --prompt flag)
        result = subprocess.run(
            ['ollama', 'run', 'llama2', prompt],
            capture_output=True, text=True, check=True
        )
        response_text = result.stdout.strip()
        return jsonify({"response": response_text})

    except subprocess.CalledProcessError as e:
        return jsonify({
            "error": "Failed to get response from Ollama",
            "details": e.stderr
        }), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
