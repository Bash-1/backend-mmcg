from transformers import T5Tokenizer, T5ForConditionalGeneration
import torch
from utils.config import Config

_tokenizer = None
_model = None

def load_model():
    global _tokenizer, _model
    if _model is None:
        print("Loading T5 model...")
        _tokenizer = T5Tokenizer.from_pretrained(Config.T5_MODEL)
        _model = T5ForConditionalGeneration.from_pretrained(Config.T5_MODEL)
        _model.eval()
        print("✅ T5 loaded")

def summarize_text(text, max_length=128):
    try:
        load_model()
        inputs = _tokenizer(f"summarize: {text}", return_tensors="pt", max_length=512, truncation=True)
        
        with torch.no_grad():
            outputs = _model.generate(**inputs, max_length=max_length, num_beams=4, early_stopping=True)
        
        summary = _tokenizer.decode(outputs[0], skip_special_tokens=True)
        return {'summary': summary.strip(), 'status': 'success'}
    except Exception as e:
        return {'error': str(e), 'status': 'error'}
