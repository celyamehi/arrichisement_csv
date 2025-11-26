"""
Script Python pour enrichir un CSV avec la forme juridique via Google Gemini
Alternative au workflow n8n si celui-ci pose problème
"""

import csv
import os
from pathlib import Path
import google.generativeai as genai

# Configuration
INPUT_CSV = r"c:\Users\admin\Desktop\AUTO_CSV\sample_companies.csv"
OUTPUT_CSV = r"c:\Users\admin\Desktop\AUTO_CSV\companies_with_legal_form_python.csv"
GEMINI_API_KEY = "VOTRE_CLE_API_GEMINI"  # À remplacer par votre clé API

def get_legal_form(company_name: str, address: str, siret: str) -> str:
    """
    Demande à Gemini la forme juridique d'une entreprise
    
    Args:
        company_name: Nom de l'entreprise
        address: Adresse de l'entreprise
        siret: Numéro SIRET (peut être vide)
    
    Returns:
        La forme juridique (SARL, SAS, etc.)
    """
    try:
        # Configuration de Gemini
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel('gemini-pro')
        
        # Construction du prompt
        siret_info = f'with SIRET number "{siret}"' if siret else "without SIRET number"
        prompt = f'''Based on the company name "{company_name}" {siret_info} located at "{address}", what is the legal form of this French company? 
Please respond with only the legal form (e.g., SARL, SAS, SA, EI, EURL, SASU, etc.) without any additional explanation.'''
        
        # Appel à Gemini
        response = model.generate_content(prompt)
        legal_form = response.text.strip()
        
        print(f"✓ {company_name}: {legal_form}")
        return legal_form
        
    except Exception as e:
        print(f"✗ Erreur pour {company_name}: {e}")
        return "ERREUR"

def process_csv():
    """
    Lit le CSV d'entrée, enrichit avec la forme juridique, et crée le CSV de sortie
    """
    # Vérifier que le fichier d'entrée existe
    if not os.path.exists(INPUT_CSV):
        print(f"❌ Fichier d'entrée introuvable: {INPUT_CSV}")
        return
    
    # Lire le CSV d'entrée
    companies = []
    with open(INPUT_CSV, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        companies = list(reader)
    
    print(f"📄 {len(companies)} entreprises trouvées dans le fichier d'entrée")
    print("🔄 Traitement en cours...\n")
    
    # Enrichir chaque entreprise avec la forme juridique
    for i, company in enumerate(companies, 1):
        print(f"[{i}/{len(companies)}] ", end="")
        
        company_name = company.get("Nom entreprise", "")
        address = company.get("Adresse", "")
        siret = company.get("Numero de siret", "")
        
        # Obtenir la forme juridique via Gemini
        legal_form = get_legal_form(company_name, address, siret)
        
        # Ajouter la colonne
        company["Forme Juridique"] = legal_form
    
    # Écrire le CSV de sortie
    print(f"\n💾 Écriture du fichier de sortie: {OUTPUT_CSV}")
    
    fieldnames = ["Nom entreprise", "Adresse", "Numero de siret", "Forme Juridique"]
    
    with open(OUTPUT_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(companies)
    
    print(f"✅ Terminé ! Fichier créé: {OUTPUT_CSV}")
    print(f"📊 {len(companies)} entreprises enrichies avec leur forme juridique")

if __name__ == "__main__":
    print("=" * 60)
    print("🚀 Enrichissement CSV avec Forme Juridique via Gemini")
    print("=" * 60)
    print()
    
    # Vérifier la clé API
    if GEMINI_API_KEY == "VOTRE_CLE_API_GEMINI":
        print("⚠️  ATTENTION: Vous devez configurer votre clé API Gemini")
        print("   Modifiez la variable GEMINI_API_KEY dans le script")
        print()
        print("   Pour obtenir une clé API:")
        print("   1. Allez sur https://makersuite.google.com/app/apikey")
        print("   2. Créez une clé API")
        print("   3. Remplacez GEMINI_API_KEY dans ce script")
        exit(1)
    
    process_csv()
