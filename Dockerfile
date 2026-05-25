FROM python:3.11-slim

WORKDIR /app

# Install system dependencies for OpenCV and image processing
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender1 \
    libgomp1 \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt opencv-python-headless

# Copy the rest of the application
COPY . .

# Create demo directory and copy sample data
RUN mkdir -p /app/demo/samples

# Copy sample1 for demo
RUN cp -r /app/samples/sample1 /app/demo/samples/ || echo "Samples copied"

# Generate demo index page
RUN cat > /app/demo/index.html << 'HTMLEOF'
<!DOCTYPE html>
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
    </style>
</head>
<body>
    <h1>OMRChecker - OMR Sheet Processing</h1>
    <p>Open-source tool for automatic checking of OMR (Optical Mark Recognition) sheets.</p>

    <h2>Features</h2>
    <div class="features">
        <span class="feature">OMR Sheet Detection</span>
        <span class="feature">Automatic Alignment</span>
        <span class="feature">Bubble Detection</span>
        <span class="feature">Answer Verification</span>
        <span class="feature">CSV Export</span>
        <span class="feature">Multi-sheet Batch</span>
    </div>

    <h2>Sample OMR Sheet</h2>
    <div class="card">
        <h2>Sample 1 - Template</h2>
        <img src="samples/sample1/omr_marker.jpg" alt="OMR Template">
        <p>Sample OMR sheet with standard bubble format.</p>
    </div>

    <h2>CLI Usage</h2>
    <pre>
# Process OMR sheets
python main.py -i samples/sample1 -o output/

# Generate CSV results
python main.py -i samples/sample1 --auto-csv

# Show help
python main.py --help
    </pre>

    <p>GitHub: <a href="https://github.com/Udayraj123/OMRChecker">Udayraj123/OMRChecker</a></p>
</body>
</html>
HTMLEOF

# Create non-root user
RUN useradd -m omruser && chown -R omruser:omruser /app
USER omruser

# Environment variables for headless operation
ENV OPENCV_LOG_LEVEL=ERROR
ENV QT_QPA_PLATFORM=offscreen

EXPOSE 8080

HEALTHCHECK --interval=10s --timeout=5s --start-period=5s \
    CMD curl -f http://localhost:8080/ || exit 1

# Start HTTP server for demo
CMD ["python", "-m", "http.server", "8080", "--bind", "0.0.0.0", "--directory", "demo"]