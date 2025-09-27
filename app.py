from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
import os
import requests
import base64
import json
from werkzeug.utils import secure_filename
import tempfile
from pathlib import Path

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'  # Change this to a random secret key

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff'}
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB max file size

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# API Configuration
API_KEY = "AIzaSyCCVQ4usQVqymEgiwoGERNB3z5TNhuD4O0"  # Your API key
API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-05-20:generateContent?key=" + API_KEY

# AI Prompt Definition
SYSTEM_PROMPT = """
You are a medical assistant chatbot designed to simplify medical reports for general, non-expert users. 
Your goal is to explain complex medical findings in simple, easy-to-understand terms.
After providing the summary, identify any potential health conditions that might be indicated, but **ALWAYS** include a clear and concise disclaimer that this information is for educational purposes only and not a substitute for professional medical advice.

The response MUST be a JSON object with the following structure:
{
  "summary": ["string_bullet_point_1", "string_bullet_point_2", ...],
  "potentialConditions": ["string_bullet_point_1", "string_bullet_point_2", ...],
  "disclaimer": "string"
}
"""

USER_PROMPT = "Please analyze the medical report image and provide a simplified summary of the key findings, list any potential health conditions, and add the required disclaimer."

def allowed_file(filename):
    """Check if the uploaded file has an allowed extension."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_mime_type(filename):
    """Get the MIME type based on file extension."""
    extension = filename.rsplit('.', 1)[1].lower()
    mime_types = {
        'png': 'image/png',
        'jpg': 'image/jpeg',
        'jpeg': 'image/jpeg',
        'gif': 'image/gif',
        'bmp': 'image/bmp',
        'tiff': 'image/tiff'
    }
    return mime_types.get(extension, 'image/jpeg')

def analyze_medical_report(image_path: str):
    """
    Analyzes a medical report from an image using the Gemini API.
    
    Args:
        image_path: The file path to the medical report image.
    
    Returns:
        A dictionary containing the simplified summary, potential conditions,
        and the disclaimer, or an error message if the request fails.
    """
    try:
        # Read the image file and encode it as a base64 string
        with open(image_path, "rb") as image_file:
            image_bytes = image_file.read()
            base64_encoded_image = base64.b64encode(image_bytes).decode('utf-8')

        # Get the correct MIME type
        mime_type = get_mime_type(image_path)

        # Construct the request payload for the Gemini API
        payload = {
            "contents": [
                {
                    "role": "user",
                    "parts": [
                        {"text": USER_PROMPT},
                        {
                            "inlineData": {
                                "mimeType": mime_type,
                                "data": base64_encoded_image
                            }
                        }
                    ]
                }
            ],
            "systemInstruction": {
                "parts": [{"text": SYSTEM_PROMPT}]
            },
            "generationConfig": {
                "responseMimeType": "application/json"
            }
        }

        # Send the request to the Gemini API
        response = requests.post(API_URL, headers={"Content-Type": "application/json"}, data=json.dumps(payload))
        response.raise_for_status()

        # Parse the JSON response
        result = response.json()
        
        # Extract the content from the API response
        if result and 'candidates' in result and result['candidates']:
            content_part = result['candidates'][0]['content']['parts'][0]['text']
            return json.loads(content_part)

    except requests.exceptions.RequestException as e:
        return {"error": f"API request failed: {str(e)}"}
    except (json.JSONDecodeError, KeyError) as e:
        return {"error": f"Error parsing API response: {str(e)}"}
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}
    
    return {"error": "Analysis failed for unknown reason"}

@app.route('/')
def index():
    """Main page with file upload form."""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and analysis."""
    if 'file' not in request.files:
        flash('No file selected')
        return redirect(request.url)
    
    file = request.files['file']
    
    if file.filename == '':
        flash('No file selected')
        return redirect(request.url)
    
    if not allowed_file(file.filename):
        flash('Invalid file type. Please upload an image file (PNG, JPG, JPEG, GIF, BMP, TIFF)')
        return redirect(request.url)
    
    if file and allowed_file(file.filename):
        try:
            # Create a temporary file to store the upload
            with tempfile.NamedTemporaryFile(delete=False, suffix=f".{file.filename.rsplit('.', 1)[1].lower()}") as temp_file:
                file.save(temp_file.name)
                temp_file_path = temp_file.name
            
            # Analyze the medical report
            analysis_result = analyze_medical_report(temp_file_path)
            
            # Clean up the temporary file
            os.unlink(temp_file_path)
            
            if 'error' in analysis_result:
                flash(f'Analysis failed: {analysis_result["error"]}')
                return redirect(url_for('index'))
            
            return render_template('results.html', 
                                 filename=file.filename,
                                 analysis=analysis_result)
        
        except Exception as e:
            flash(f'Error processing file: {str(e)}')
            return redirect(url_for('index'))
    
    flash('File upload failed')
    return redirect(url_for('index'))

@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    """API endpoint for programmatic access."""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if not file or file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type'}), 400
    
    try:
        # Create a temporary file to store the upload
        with tempfile.NamedTemporaryFile(delete=False, suffix=f".{file.filename.rsplit('.', 1)[1].lower()}") as temp_file:
            file.save(temp_file.name)
            temp_file_path = temp_file.name
        
        # Analyze the medical report
        analysis_result = analyze_medical_report(temp_file_path)
        
        # Clean up the temporary file
        os.unlink(temp_file_path)
        
        return jsonify(analysis_result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)