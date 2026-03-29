import json
import os

CONFIG_FILE = "config.json"

class Config:
    def __init__(self):
        self.api_key = ""
        self.api_url = ""
        self.model = "qwen-max"
        self.load()
    
    def load(self):
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.api_key = data.get('api_key', '')
                    self.api_url = data.get('api_url', '')
                    self.model = data.get('model', 'qwen-max')
            except:
                pass
    
    def save(self):
        try:
            with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
                json.dump({
                    'api_key': self.api_key,
                    'api_url': self.api_url,
                    'model': self.model
                }, f, ensure_ascii=False, indent=2)
            return True
        except:
            return False
    
    def is_valid(self):
        return bool(self.api_key and self.api_url and self.model)

config = Config()
