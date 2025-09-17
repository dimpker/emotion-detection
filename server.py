"""
Flask web application for emotion detection using Watson NLP.

This module provides a web interface for analyzing emotions in text
using the Watson NLP Emotion Detection service.
"""

from flask import Flask, render_template, request
from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.route('/')
def index():
    """
    Render the main page.

    Returns:
        str: Rendered HTML template for the main page
    """
    return render_template('index.html')


@app.route('/emotionDetector')
def emotion_detector_route():
    """
    Flask route for emotion detection.

    Accepts text input via query parameters and returns emotion analysis results.

    Returns:
        str: Formatted emotion analysis response or error message
    """
    # Get the text to analyze from query parameters
    text_to_analyze = request.args.get('textToAnalyze')

    # Call the emotion detector function
    result = emotion_detector(text_to_analyze)

    # Handle blank entries or errors (when dominant_emotion is None)
    if result['dominant_emotion'] is None:
        return "Invalid text! Please try again!"

    # Format the response exactly as requested
    response_text = (
        f"For the given statement, the system response is "
        f"'anger': {result['anger']}, 'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, 'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )

    return response_text


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
    