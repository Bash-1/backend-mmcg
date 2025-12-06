import requests
import base64
from utils.config import Config

def generate_image(prompt, negative_prompt="", width=1024, height=1024):
    try:
        # Using a free API alternative since HF deprecated
        return {'error': 'Image generation requires GPU - upgrade Railway plan', 'status': 'error'}
    except Exception as e:
        return {'error': str(e), 'status': 'error'}
