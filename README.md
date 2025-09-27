# 🏥 Medical Report Analyzer

A web-based application that uses AI to analyze medical report images and provide simplified summaries for general users.

## ✨ Features

- **Easy Upload**: Drag and drop or click to upload medical report images
- **AI-Powered Analysis**: Uses Google's Gemini AI to analyze medical reports
- **Simplified Summaries**: Converts complex medical terminology into easy-to-understand language
- **Potential Conditions**: Identifies possible health conditions indicated by the report
- **Professional Disclaimers**: Always includes appropriate medical disclaimers
- **Multiple Formats**: Supports PNG, JPG, JPEG, GIF, BMP, and TIFF images
- **Responsive Design**: Works on desktop and mobile devices
- **Print-Friendly**: Results can be printed for offline reference

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)

**For Windows:**
1. Double-click `setup_and_run.bat`
2. The script will install dependencies and start the application
3. Open your browser to `http://localhost:5000`

**For Linux/Mac:**
1. Make the script executable: `chmod +x setup_and_run.sh`
2. Run: `./setup_and_run.sh`
3. Open your browser to `http://localhost:5000`

### Option 2: Manual Setup

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the Application:**
   ```bash
   python app.py
   ```

3. **Open Your Browser:**
   Navigate to `http://localhost:5000`

## 📋 Requirements

- Python 3.7 or higher
- Internet connection (for AI API calls)
- Google AI API key (already included in the code)

## 🖥️ How to Use

1. **Access the Web Interface:**
   - Open your browser and go to `http://localhost:5000`

2. **Upload a Medical Report:**
   - Click "Choose Medical Report Image" button
   - Select an image file of your medical report
   - Supported formats: PNG, JPG, JPEG, GIF, BMP, TIFF
   - Maximum file size: 16MB

3. **View Results:**
   - The AI will analyze your report and provide:
     - **Key Findings Summary**: Simplified explanation of medical findings
     - **Potential Health Conditions**: Possible conditions indicated by the report
     - **Important Disclaimer**: Medical advice disclaimer

4. **Print or Save:**
   - Use the "Print Results" button to save or print the analysis
   - Use "Analyze Another Report" to upload a new image

## 🔧 Configuration

### API Key Setup
The application uses Google's Gemini AI API. The API key is already configured in the code, but you can change it in:
- `app.py` (line 18)
- `medical_analyzer.py` (line 219)

### File Upload Settings
You can modify these settings in `app.py`:
- `MAX_FILE_SIZE`: Maximum upload size (default: 16MB)
- `ALLOWED_EXTENSIONS`: Supported file types
- `UPLOAD_FOLDER`: Directory for temporary file storage

## 📁 Project Structure

```
medical-report-analyzer/
├── app.py                 # Main Flask application
├── medical_analyzer.py    # Core analysis logic
├── requirements.txt       # Python dependencies
├── setup_and_run.bat     # Windows setup script
├── setup_and_run.sh      # Linux/Mac setup script
├── README.md             # This file
└── templates/
    ├── index.html        # Upload page
    └── results.html      # Results display page
```

## 🔒 Privacy & Security

- **No Data Storage**: Uploaded images are processed in memory and immediately deleted
- **Temporary Files**: Any temporary files are automatically removed after processing
- **Local Processing**: All processing happens on your local machine
- **API Communication**: Only image data is sent to Google's AI service for analysis

## ⚠️ Important Disclaimers

- **Not Medical Advice**: This tool is for educational purposes only
- **Consult Professionals**: Always consult qualified healthcare professionals for medical advice
- **Accuracy**: AI analysis may not be 100% accurate
- **Emergency**: For medical emergencies, contact emergency services immediately

## 🛠️ Troubleshooting

### Common Issues:

1. **Import Errors:**
   - Make sure you've installed all dependencies: `pip install -r requirements.txt`
   - Check that you're using Python 3.7 or higher

2. **File Upload Issues:**
   - Check file size (must be under 16MB)
   - Ensure file format is supported
   - Try a different image format

3. **Analysis Fails:**
   - Check your internet connection
   - Verify the API key is valid
   - Try with a clearer image

4. **Port Already in Use:**
   - Change the port in `app.py` (line 185): `app.run(debug=True, host='0.0.0.0', port=5001)`

## 🔗 API Usage

The application also provides a REST API endpoint:

```bash
POST /api/analyze
Content-Type: multipart/form-data

# Upload file with key 'file'
curl -X POST -F "file=@your_report.jpg" http://localhost:5000/api/analyze
```

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## 📞 Support

If you encounter any issues or have questions:
1. Check the troubleshooting section above
2. Create an issue in the project repository
3. Make sure your API key is valid and has proper permissions

---

**Remember**: This tool is for educational purposes only and should not replace professional medical advice. Always consult with qualified healthcare professionals for medical concerns.