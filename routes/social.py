from flask import Blueprint, request, jsonify
from services.sd_service import generate_image
from services.music_service import generate_music

social_bp = Blueprint('social', __name__)

@social_bp.route('/generate-image', methods=['POST'])
def gen_image():
    try:
        data = request.json
        if not data.get('prompt'):
            return jsonify({'error': 'No prompt', 'status': 'error'}), 400
        result = generate_image(data['prompt'], data.get('negative_prompt', ''))
        return jsonify(result), 200 if result['status'] == 'success' else 500
    except Exception as e:
        return jsonify({'error': str(e), 'status': 'error'}), 500

@social_bp.route('/generate-music', methods=['POST'])
def gen_music():
    try:
        data = request.json
        if not data.get('prompt'):
            return jsonify({'error': 'No prompt', 'status': 'error'}), 400
        result = generate_music(data['prompt'], data.get('duration', 10))
        return jsonify(result), 200 if result['status'] == 'success' else 500
    except Exception as e:
        return jsonify({'error': str(e), 'status': 'error'}), 500
