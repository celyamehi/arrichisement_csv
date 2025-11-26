"""
Script pour lister les modèles Gemini disponibles
"""

import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('GEMINI_API_KEY')
genai.configure(api_key=api_key)

print("=" * 60)
print("📋 Liste des modèles Gemini disponibles")
print("=" * 60)
print()

try:
    for model in genai.list_models():
        if 'generateContent' in model.supported_generation_methods:
            print(f"✓ {model.name}")
            print(f"  Description: {model.description}")
            print(f"  Méthodes: {', '.join(model.supported_generation_methods)}")
            print()
except Exception as e:
    print(f"✗ Erreur: {e}")
