"""
Service pour interagir avec l'API Google Gemini
Gère l'obtention de la forme juridique des entreprises
"""

import os
import time
from typing import Optional
import google.generativeai as genai
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

class GeminiService:
    """Service pour interagir avec Google Gemini"""
    
    def __init__(self):
        """Initialise le service Gemini avec la clé API"""
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY non trouvée dans le fichier .env")
        
        genai.configure(api_key=api_key)
        # Utiliser gemini-flash-latest (nom correct dans l'API)
        self.model = genai.GenerativeModel('gemini-flash-latest')
        print("✓ Service Gemini initialisé avec succès")
    
    def get_legal_form(
        self, 
        company_name: str, 
        address: str, 
        siret: Optional[str] = None,
        max_retries: int = 3
    ) -> str:
        """
        Obtient la forme juridique d'une entreprise via Gemini
        
        Args:
            company_name: Nom de l'entreprise
            address: Adresse de l'entreprise
            siret: Numéro SIRET (optionnel)
            max_retries: Nombre maximum de tentatives en cas d'erreur
        
        Returns:
            La forme juridique (SARL, SAS, SA, etc.)
        """
        # Construction du prompt
        siret_info = f'avec le numéro SIRET "{siret}"' if siret and siret.strip() else "sans numéro SIRET"
        
        prompt = f"""Tu es un expert en identification d'entreprises françaises. 

Recherche sur societe.com ou dans tes connaissances l'entreprise suivante :
- Nom : "{company_name}"
- Adresse : "{address}"
- SIRET : {siret_info}

Quelle est la forme juridique exacte de cette entreprise française ?

Réponds UNIQUEMENT avec la forme juridique (par exemple : SARL, SAS, SA, EI, EURL, SASU, SCI, SELARL, EIRL, etc.) sans aucune explication supplémentaire."""
        
        # Tentatives avec retry logic
        for attempt in range(max_retries):
            try:
                response = self.model.generate_content(prompt)
                legal_form = response.text.strip()
                
                # Validation basique
                if legal_form and len(legal_form) < 50:  # Forme juridique ne devrait pas être longue
                    return legal_form
                else:
                    return "INCONNU"
                    
            except Exception as e:
                print(f"⚠️  Tentative {attempt + 1}/{max_retries} échouée pour {company_name}: {e}")
                
                if attempt < max_retries - 1:
                    # Attendre avant de réessayer (backoff exponentiel)
                    wait_time = 2 ** attempt
                    time.sleep(wait_time)
                else:
                    # Dernière tentative échouée
                    print(f"✗ Impossible d'obtenir la forme juridique pour {company_name}")
                    return "ERREUR"
        
        return "ERREUR"
    
    def test_connection(self) -> bool:
        """
        Teste la connexion à l'API Gemini
        
        Returns:
            True si la connexion fonctionne, False sinon
        """
        try:
            response = self.model.generate_content("Dis simplement 'OK'")
            return response.text.strip().upper() == "OK"
        except Exception as e:
            print(f"✗ Erreur de connexion à Gemini: {e}")
            return False


# Test du service si exécuté directement
if __name__ == "__main__":
    print("=" * 60)
    print("🧪 Test du Service Gemini")
    print("=" * 60)
    print()
    
    try:
        # Initialisation
        service = GeminiService()
        
        # Test de connexion
        print("Test de connexion...", end=" ")
        if service.test_connection():
            print("✓ Connexion OK")
        else:
            print("✗ Connexion échouée")
            exit(1)
        
        print()
        
        # Test avec une entreprise
        print("Test avec une entreprise exemple...")
        legal_form = service.get_legal_form(
            company_name="Boulangerie Martin",
            address="15 Rue de la Paix 75002 Paris",
            siret="12345678901234"
        )
        print(f"✓ Forme juridique obtenue: {legal_form}")
        
        print()
        print("✅ Tous les tests sont passés !")
        
    except Exception as e:
        print(f"✗ Erreur: {e}")
        exit(1)
