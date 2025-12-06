from flask import Flask, jsonify
from flask_cors import CORS
from routes.education import education_bp
from routes.social import social_bp

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

app.register_blueprint(education_bp, url_prefix='/api/education')
app.register_blueprint(social_bp, url_prefix='/api/social')

@app.route('/api/health')
def health():
    return jsonify({'status': 'healthy', 'service': 'ContentForge AI'})

@app.route('/')
def root():
    return jsonify({'message': 'ContentForge AI API', 'status': 'running'})

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
