from flask import Flask, jsonify
import os
import socket

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        'message': 'Привет! Сервер работает',
        'hostname': socket.gethostname(),
        'version': '1.1'
    })

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'}), 200

@app.route('/info')
def info():
    return jsonify({
        'hostname': socket.gethostname(),
        'python_version': os.sys.version,
        'pid': os.getpid()
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))

    app.run(host='0.0.0.0', port=port, debug=False)
