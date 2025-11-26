"""
Application Flask pour enrichir des fichiers CSV avec la forme juridique
Upload CSV → Traitement avec Gemini → Téléchargement CSV enrichi
"""

import os
import csv
import io
from flask import Flask, render_template, request, send_file, jsonify
from werkzeug.utils import secure_filename
from gemini_service import GeminiService

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024  # 10 MB max

# Initialisation du service Gemini
try:
    gemini_service = GeminiService()
    print("✓ Application initialisée avec succès")
except Exception as e:
    print(f"✗ Erreur lors de l'initialisation: {e}")
    gemini_service = None


@app.route('/')
def index():
    """Page d'accueil avec l'interface d'upload"""
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload_file():
    """
    Endpoint pour uploader et traiter le fichier CSV
    
    Returns:
        Le fichier CSV enrichi en téléchargement
    """
    try:
        # Vérification du service Gemini
        if not gemini_service:
            return jsonify({'error': 'Service Gemini non disponible'}), 500
        
        # Vérification du fichier
        if 'file' not in request.files:
            return jsonify({'error': 'Aucun fichier fourni'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'Nom de fichier vide'}), 400
        
        if not file.filename.endswith('.csv'):
            return jsonify({'error': 'Le fichier doit être au format CSV'}), 400
        
        # Lecture du CSV
        stream = io.StringIO(file.stream.read().decode("UTF-8"), newline=None)
        # Détecter le délimiteur (virgule ou point-virgule)
        sample = stream.read(1024)
        stream.seek(0)
        delimiter = ';' if sample.count(';') > sample.count(',') else ','
        
        csv_reader = csv.DictReader(stream, delimiter=delimiter)
        
        # Vérification des colonnes requises
        required_columns = ['Nom', 'Adresse']
        if not all(col in csv_reader.fieldnames for col in required_columns):
            return jsonify({
                'error': f'Colonnes requises manquantes. Colonnes nécessaires: {", ".join(required_columns)}'
            }), 400
        
        # Traitement de chaque ligne
        companies = []
        total_lines = 0
        
        for row in csv_reader:
            total_lines += 1
            company_name = row.get('Nom', '').strip()
            # Accepter TTelephone ou Telephone
            telephone = row.get('TTelephone', row.get('Telephone', '')).strip()
            address = row.get('Adresse', '').strip()
            siret = row.get('SIRET', '').strip()
            
            # Obtenir la forme juridique via Gemini
            print(f"[{total_lines}] Traitement: {company_name}")
            legal_form = gemini_service.get_legal_form(company_name, address, siret)
            
            # Créer la ligne enrichie
            enriched_row = {
                'Nom': company_name,
                'Telephone': telephone,
                'Adresse': address,
                'SIRET': siret,
                'Forme Juridique': legal_form
            }
            companies.append(enriched_row)
        
        # Création du CSV enrichi en mémoire
        output = io.StringIO()
        fieldnames = ['Nom', 'Telephone', 'Adresse', 'SIRET', 'Forme Juridique']
        writer = csv.DictWriter(output, fieldnames=fieldnames, delimiter=delimiter)
        writer.writeheader()
        
        # Normaliser les données pour l'écriture (utiliser Telephone au lieu de TTelephone)
        for company in companies:
            if 'TTelephone' in company:
                company['Telephone'] = company.pop('TTelephone')
        
        writer.writerows(companies)
        
        # Conversion en bytes pour l'envoi
        output.seek(0)
        output_bytes = io.BytesIO(output.getvalue().encode('utf-8'))
        
        print(f"✓ Traitement terminé: {total_lines} entreprises enrichies")
        
        # Envoi du fichier en téléchargement
        return send_file(
            output_bytes,
            mimetype='text/csv',
            as_attachment=True,
            download_name='companies_with_legal_form.csv'
        )
    
    except Exception as e:
        print(f"✗ Erreur lors du traitement: {e}")
        return jsonify({'error': f'Erreur lors du traitement: {str(e)}'}), 500


@app.route('/health', methods=['GET'])
def health_check():
    """Endpoint de santé pour vérifier que l'application fonctionne"""
    if gemini_service:
        return jsonify({'status': 'OK', 'gemini': 'connected'}), 200
    else:
        return jsonify({'status': 'ERROR', 'gemini': 'disconnected'}), 500


if __name__ == '__main__':
    print("=" * 60)
    print("🚀 Lancement de l'application CSV Enrichment")
    print("=" * 60)
    print()
    print("📍 URL: http://localhost:5000")
    print("📝 Prêt à traiter vos fichiers CSV !")
    print()
    print("Appuyez sur Ctrl+C pour arrêter le serveur")
    print("=" * 60)
    print()
    
    app.run(debug=True, host='0.0.0.0', port=5000)
