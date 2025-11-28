#!/usr/bin/env python3
from flask import Flask, render_template_string, redirect
import subprocess
import threading
from pathlib import Path

app = Flask(__name__)

PROJECTS = {
    "project1": {"path": "/home/log1", "port": 8006, "process": None},
    "project2": {"path": "/home/log2", "port": 8007, "process": None},    
}

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>TensorBoard Manager</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        .project { margin: 10px 0; padding: 10px; border: 1px solid #ddd; }
        a { margin-right: 10px; text-decoration: none; color: blue; }
    </style>
</head>
<body>
    <h1>TensorBoard Project Manager</h1>
    {% for name, config in projects.items() %}
    <div class="project">
        <h3>{{ name }}</h3>
        <p>Path: {{ config.path }}</p>
        <p>Port: {{ config.port }}</p>
        <a href="/start/{{ name }}" target="_blank">Start TensorBoard</a>
        <a href="http://localhost:{{ config.port }}" target="_blank">Open TensorBoard</a>
    </div>
    {% endfor %}
</body>
</html>
"""

def start_tensorboard(project_name):
    """Start TensorBoard Process"""
    config = PROJECTS[project_name]
    if config["process"] is None:
        cmd = ["tensorboard", "--logdir", config["path"], "--port", str(config["port"])]
        process = subprocess.Popen(cmd)
        config["process"] = process

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE, projects=PROJECTS)

@app.route('/start/<project_name>')
def start_project(project_name):
    if project_name in PROJECTS:
        threading.Thread(target=start_tensorboard, args=(project_name,)).start()
        return redirect(f"http://localhost:{PROJECTS[project_name]['port']}")
    return "Project not found"

if __name__ == '__main__':
    app.run(port=5000, debug=True)