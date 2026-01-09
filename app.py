from flask import Flask, jsonify, render_template_string
import os
import socket
from datetime import datetime

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Kubernetes Flask Web App</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        h1 {
            color: #333;
            text-align: center;
            margin-bottom: 30px;
        }
        .pod-box {
            background: #e3f2fd;
            padding: 15px;
            border-radius: 5px;
            margin-bottom: 20px;
            text-align: center;
        }
        .pod-box strong {
            color: #1976d2;
            font-size: 1.2em;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 20px;
        }
        td {
            padding: 12px;
            border-bottom: 1px solid #ddd;
        }
        td:first-child {
            font-weight: bold;
            width: 30%;
            color: #555;
        }
        td:last-child {
            color: #333;
            font-family: monospace;
        }
        button {
            width: 100%;
            padding: 12px;
            background: #1976d2;
            color: white;
            border: none;
            border-radius: 5px;
            font-size: 1em;
            cursor: pointer;
        }
        button:hover {
            background: #1565c0;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Welcome to Kubernetes Project</h1>
        
        <div class="pod-box">
            <strong>{{ pod_name }}</strong>
        </div>
        
        <table>
            <tr>
                <td>Pod Name</td>
                <td>{{ pod_name }}</td>
            </tr>
            <tr>
                <td>Pod IP</td>
                <td>{{ pod_ip }}</td>
            </tr>
            <tr>
                <td>Hostname</td>
                <td>{{ hostname }}</td>
            </tr>
            <tr>
                <td>Node</td>
                <td>{{ node_name }}</td>
            </tr>
            <tr>
                <td>Timestamp</td>
                <td>{{ timestamp }}</td>
            </tr>
        </table>
        
        <button onclick="location.reload()">Refresh Page</button>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    """
    Main endpoint that returns pod information
    Shows which pod handled the request for load balancing demonstration
    """
    pod_name = os.getenv('POD_NAME', 'unknown-pod')
    pod_ip = os.getenv('POD_IP', 'unknown-ip')
    node_name = os.getenv('NODE_NAME', 'unknown-node')
    hostname = socket.gethostname()
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    return render_template_string(
        HTML_TEMPLATE,
        pod_name=pod_name,
        pod_ip=pod_ip,
        node_name=node_name,
        hostname=hostname,
        timestamp=timestamp
    )

@app.route('/health')
def health():
    """
    Health check endpoint for Kubernetes liveness/readiness probes
    """
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=False)
