"""
Medical Report Analysis Module
This module contains the core functionality for analyzing medical reports using AI.
"""

import requests
import base64
import json
import os
from typing import Dict, Any, Optional


class MedicalReportAnalyzer:
    """
    A class to analyze medical reports using the Gemini AI API.
    """
    
    def __init__(self, api_key: str, model: str = "gemini-2.5-flash-preview-05-20"):
        """
        Initialize the analyzer with API credentials.
        
        Args:
            api_key: Your Google AI API key
            model: The Gemini model to use for analysis
        """
        self.api_key = api_key
        self.model = model
        self.api_url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        
        # System prompt for the AI
        self.system_prompt = """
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
        
        # User prompt for image analysis
        self.user_prompt = "Please analyze the medical report image and provide a simplified summary of the key findings, list any potential health conditions, and add the required disclaimer."
    
    def get_mime_type(self, filename: str) -> str:
        """
        Get the MIME type based on file extension.
        
        Args:
            filename: The name of the file
            
        Returns:
            The MIME type string
        """
        extension = filename.lower().split('.')[-1]
        mime_types = {
            'png': 'image/png',
            'jpg': 'image/jpeg',
            'jpeg': 'image/jpeg',
            'gif': 'image/gif',
            'bmp': 'image/bmp',
            'tiff': 'image/tiff',
            'webp': 'image/webp'
        }
        return mime_types.get(extension, 'image/jpeg')
    
    def analyze_image(self, image_path: str) -> Dict[str, Any]:
        """
        Analyze a medical report image using the Gemini API.
        
        Args:
            image_path: Path to the medical report image
            
        Returns:
            Dictionary containing analysis results or error information
        """
        try:
            # Validate file exists
            if not os.path.exists(image_path):
                return {"error": f"File not found: {image_path}"}
            
            # Read and encode the image
            with open(image_path, "rb") as image_file:
                image_bytes = image_file.read()
                base64_encoded_image = base64.b64encode(image_bytes).decode('utf-8')
            
            # Get the correct MIME type
            mime_type = self.get_mime_type(image_path)
            
            # Construct the API request payload
            payload = {
                "contents": [
                    {
                        "role": "user",
                        "parts": [
                            {"text": self.user_prompt},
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
                    "parts": [{"text": self.system_prompt}]
                },
                "generationConfig": {
                    "responseMimeType": "application/json",
                    "temperature": 0.1,
                    "maxOutputTokens": 2048
                }
            }
            
            # Send request to Gemini API
            response = requests.post(
                self.api_url, 
                headers={"Content-Type": "application/json"}, 
                data=json.dumps(payload),
                timeout=30
            )
            response.raise_for_status()
            
            # Parse the response
            result = response.json()
            
            # Extract content from API response
            if result and 'candidates' in result and result['candidates']:
                content_part = result['candidates'][0]['content']['parts'][0]['text']
                analysis_result = json.loads(content_part)
                
                # Validate the response structure
                if self._validate_response(analysis_result):
                    return analysis_result
                else:
                    return {"error": "Invalid response format from AI"}
            else:
                return {"error": "No analysis results returned from AI"}
                
        except requests.exceptions.Timeout:
            return {"error": "Request timed out. Please try again."}
        except requests.exceptions.RequestException as e:
            return {"error": f"API request failed: {str(e)}"}
        except json.JSONDecodeError as e:
            return {"error": f"Error parsing AI response: {str(e)}"}
        except FileNotFoundError:
            return {"error": "Image file not found"}
        except Exception as e:
            return {"error": f"Unexpected error: {str(e)}"}
    
    def _validate_response(self, response: Dict[str, Any]) -> bool:
        """
        Validate that the AI response has the expected structure.
        
        Args:
            response: The response dictionary to validate
            
        Returns:
            True if valid, False otherwise
        """
        required_keys = ['summary', 'potentialConditions', 'disclaimer']
        
        for key in required_keys:
            if key not in response:
                return False
            
            if key in ['summary', 'potentialConditions']:
                if not isinstance(response[key], list):
                    return False
            elif key == 'disclaimer':
                if not isinstance(response[key], str):
                    return False
        
        return True
    
    def analyze_from_base64(self, base64_image: str, mime_type: str = "image/jpeg") -> Dict[str, Any]:
        """
        Analyze a medical report from base64 encoded image data.
        
        Args:
            base64_image: Base64 encoded image data
            mime_type: MIME type of the image
            
        Returns:
            Dictionary containing analysis results or error information
        """
        try:
            # Construct the API request payload
            payload = {
                "contents": [
                    {
                        "role": "user",
                        "parts": [
                            {"text": self.user_prompt},
                            {
                                "inlineData": {
                                    "mimeType": mime_type,
                                    "data": base64_image
                                }
                            }
                        ]
                    }
                ],
                "systemInstruction": {
                    "parts": [{"text": self.system_prompt}]
                },
                "generationConfig": {
                    "responseMimeType": "application/json",
                    "temperature": 0.1,
                    "maxOutputTokens": 2048
                }
            }
            
            # Send request to Gemini API
            response = requests.post(
                self.api_url, 
                headers={"Content-Type": "application/json"}, 
                data=json.dumps(payload),
                timeout=30
            )
            response.raise_for_status()
            
            # Parse the response
            result = response.json()
            
            # Extract content from API response
            if result and 'candidates' in result and result['candidates']:
                content_part = result['candidates'][0]['content']['parts'][0]['text']
                analysis_result = json.loads(content_part)
                
                # Validate the response structure
                if self._validate_response(analysis_result):
                    return analysis_result
                else:
                    return {"error": "Invalid response format from AI"}
            else:
                return {"error": "No analysis results returned from AI"}
                
        except requests.exceptions.Timeout:
            return {"error": "Request timed out. Please try again."}
        except requests.exceptions.RequestException as e:
            return {"error": f"API request failed: {str(e)}"}
        except json.JSONDecodeError as e:
            return {"error": f"Error parsing AI response: {str(e)}"}
        except Exception as e:
            return {"error": f"Unexpected error: {str(e)}"}


# Convenience function for backward compatibility
def analyze_medical_report(image_path: str, api_key: str = None) -> Dict[str, Any]:
    """
    Convenience function to analyze a medical report image.
    
    Args:
        image_path: Path to the medical report image
        api_key: Google AI API key (optional, will use default if not provided)
        
    Returns:
        Dictionary containing analysis results or error information
    """
    if api_key is None:
        # Use the default API key from the original code
        api_key = "AIzaSyCCVQ4usQVqymEgiwoGERNB3z5TNhuD4O0"
    
    analyzer = MedicalReportAnalyzer(api_key)
    return analyzer.analyze_image(image_path)


# Example usage
if __name__ == "__main__":
    # Example usage of the analyzer
    API_KEY = "AIzaSyCCVQ4usQVqymEgiwoGERNB3z5TNhuD4O0"  # Your API key
    
    analyzer = MedicalReportAnalyzer(API_KEY)
    
    # Replace with the path to your medical report image
    image_path = "path/to/your/medical_report.jpg"
    
    if os.path.exists(image_path):
        print(f"Analyzing medical report from '{image_path}'...")
        result = analyzer.analyze_image(image_path)
        
        if 'error' in result:
            print(f"Error: {result['error']}")
        else:
            print("\n--- Summary ---")
            for bullet in result.get("summary", []):
                print(f"- {bullet}")
            
            print("\n--- Potential Conditions ---")
            for bullet in result.get("potentialConditions", []):
                print(f"- {bullet}")
            
            print("\n--- Disclaimer ---")
            print(result.get("disclaimer", ""))
    else:
        print(f"Image file not found: {image_path}")
        print("Please update the image_path variable with the correct path to your medical report image.")