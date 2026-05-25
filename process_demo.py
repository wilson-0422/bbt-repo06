#!/usr/bin/env python
"""
Process OMR samples and generate a demo HTML page
"""
import os
import json
import shutil
from pathlib import Path

# Create output directory
os.makedirs('/app/demo', exist_ok=True)

# Sample directories to process
SAMPLES = ['sample1']

# Copy sample images to demo
for sample in SAMPLES:
    src_dir = f'/app/samples/{sample}'
    dst_dir = f'/app/demo/{sample}'
    if os.path.exists(src_dir):
        shutil.copytree(src_dir, dst_dir, dirs_exist_ok=True)

# Create index HTML
html_content = '''<!DOCTYPE html>
<html>
<head>
    <title>OMRChecker Demo</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 1200px; margin: 20px auto; padding: 20px; }
        h1 { color: #2196F3; }
        .card { background: #f5f5f5; padding: 20px; margin: 15px 0; border-radius: 8px; border-left: 4px solid #2196F3; }
        h2 { color: #333; margin-top: 0; }
        img { max-width: 100%; height: auto; margin: 10px 0; border: 1px solid #ddd; }
        .features { display: flex; flex-wrap: wrap; gap: 10px; margin: 20px 0; }
        .feature { background: #e3f2fd; padding: 8px 15px; border-radius: 4px; }
        pre { background: #263238; color: #eee; padding: 15px; border-radius: 5px; overflow-x: auto; }
        table { border-collapse: collapse; width: 100%; margin: 10px 0; }
        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
        th { background: #2196F3; color: white; }
    </style>
</head>
<body>
    <h1>📋 OMRChecker - OMR Sheet Processing</h1>
    <p>Open-source tool for automatic checking of OMR (Optical Mark Recognition) sheets.</p>

    <h2>Features</h2>
    <div class="features">
        <span class="feature">✅ OMR Sheet Detection</span>
        <span class="feature">✅ Automatic Alignment</span>
        <span class="feature">✅ Bubble Detection</span>
        <span class="feature">✅ Answer Verification</span>
        <span class="feature">✅ CSV Export</span>
        <span class="feature">✅ Multi-sheet Batch</span>
    </div>

    <h2>Sample Processing</h2>
    <div class="card">
        <h2>Sample 1 - Basic OMR Sheet</h2>
        <p>Sample OMR sheet with standard bubble format.</p>
        <h3>Input Template:</h3>
        <img src="sample1/omr_marker.jpg" alt="OMR Template">
        <h3>Configuration:</h3>
        <pre>
{
  "dimensions": ["A4", "500", "500"],
  "qBlocks": [...],
  "singles": [...]
}
        </pre>
    </div>

    <h2>Usage</h2>
    <pre>
# Process OMR sheets
python main.py -i samples/sample1 -o output/

# Generate CSV results
python main.py -i samples/sample1 --auto-csv
    </pre>

    <h2>Supported Formats</h2>
    <table>
        <tr><th>Format</th><th>Status</th></tr>
        <tr><td>JPEG</td><td>✅ Supported</td></tr>
        <tr><td>PNG</td><td>✅ Supported</td></tr>
        <tr><td>PDF</td><td>✅ Supported (with conversion)</td></tr>
    </table>

    <p style="color:#666;margin-top:30px;">
        GitHub: <a href="https://github.com/Udayraj123/OMRChecker">Udayraj123/OMRChecker</a>
    </p>
</body>
</html>
'''

with open('/app/demo/index.html', 'w') as f:
    f.write(html_content)

print('Demo files generated successfully!')
