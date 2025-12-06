from flask import Blueprint, request, jsonify
from services.t5_service import summarize_text
from services.qwen_service import answer_question

education_bp = Blueprint('education', __name__)

@education_bp.route('/summarize', methods=['POST'])
def summarize():
    try:
        data = request.json
        if not data.get('text'):
            return jsonify({'error': 'No text', 'status': 'error'}), 400
        result = summarize_text(data['text'])
        return jsonify(result), 200 if result['status'] == 'success' else 500
    except Exception as e:
        return jsonify({'error': str(e), 'status': 'error'}), 500

@education_bp.route('/qa', methods=['POST'])
def qa():
    try:
        data = request.json
        if not data.get('question'):
            return jsonify({'error': 'No question', 'status': 'error'}), 400
        result = answer_question(data['question'], data.get('image'))
        return jsonify(result), 200
    except Exception as e:
        return jsonify({'error': str(e), 'status': 'error'}), 500
