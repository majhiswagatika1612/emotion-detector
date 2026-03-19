# Emotion Detector AI

This application analyzes the emotion of a given text using the Watson NLP API.
It is built with a Python Flask backend and a simple HTML/Bootstrap frontend.

## Features
- Emotion detection (anger, disgust, fear, joy, sadness)
- Dominant emotion identification
- Web interface for easy interaction
- Unit tests for logic verification

## Installation
1. Install dependencies:
   ```bash
   pip install flask requests
   ```
2. Run the application:
   ```bash
   python3 server.py
   ```
3. Access the application at `http://localhost:3000`

## Testing
Run the unit tests:
```bash
python3 test_emotion_detection.py
```

## Project Structure
- `EmotionDetection/`: Contains the logic for emotion detection.
- `templates/`: Contains the HTML template for the web interface.
- `server.py`: The Flask application.
- `test_emotion_detection.py`: Unit tests for the application.
- `requirements.txt`: List of dependencies.
