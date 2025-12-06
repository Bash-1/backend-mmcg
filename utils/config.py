import os

class Config:
    HF_TOKEN = os.environ.get('HF_TOKEN', '')
    
    T5_MODEL = "Bashaarat1/t5-small-arxiv-summarizer"
    QWEN_MODEL = "Bashaarat1/qwen2-v1-2b-scienceqa-lora-expl"
    MUSIC_MODEL = "Bashaarat1/fine-tuned-musicgen-small"
    SD_MODEL = "black-forest-labs/FLUX.1-schnell"
