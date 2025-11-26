# 🚀 CSV Enrichment - Application Web

Application web Flask pour enrichir automatiquement des fichiers CSV avec la forme juridique des entreprises françaises via Google Gemini AI.

## ✨ Fonctionnalités

- 📤 **Upload de fichiers CSV** : Interface drag & drop intuitive
- 🤖 **Intelligence Artificielle** : Utilise Google Gemini pour identifier la forme juridique
- 📥 **Téléchargement automatique** : Récupération du CSV enrichi
- 🎨 **Interface moderne** : Design premium avec glassmorphism et animations
- 🔧 **Flexible** : Support des délimiteurs `,` et `;`
- 📱 **Responsive** : Compatible mobile et desktop

## 📋 Format de fichier

### Entrée (CSV)
Votre fichier doit contenir les colonnes suivantes :
- **Nom** (requis) : Nom de l'entreprise
- **Adresse** (requis) : Adresse complète
- **Telephone** ou **TTelephone** (optionnel) : Numéro de téléphone
- **SIRET** (optionnel) : Numéro SIRET

Délimiteurs acceptés : `,` (virgule) ou `;` (point-virgule)

### Sortie (CSV)
Le fichier enrichi contient toutes les colonnes originales + :
- **Forme Juridique** : SARL, SAS, SA, EI, EURL, SASU, SCI, SELARL, etc.

## 🔧 Installation

### Prérequis
- Python 3.8+
- Clé API Google Gemini ([Obtenir une clé](https://makersuite.google.com/app/apikey))

### Étapes

1. **Cloner le repository**
```bash
git clone https://github.com/celyamehi/arrichisement_csv.git
cd arrichisement_csv
```

2. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

3. **Configurer la clé API**
Créez un fichier `.env` à la racine du projet :
```env
GEMINI_API_KEY=votre_cle_api_ici
FLASK_ENV=development
MAX_FILE_SIZE_MB=10
```

4. **Tester le service Gemini**
```bash
python gemini_service.py
```

## 🚀 Utilisation

### Lancer l'application
```bash
python app.py
```

L'application sera accessible sur : **http://localhost:5000**

### Utiliser l'interface web
1. Ouvrez http://localhost:5000 dans votre navigateur
2. Glissez-déposez votre fichier CSV ou cliquez pour le sélectionner
3. (Optionnel) Personnalisez le nom du fichier de sortie
4. Cliquez sur "Enrichir avec Gemini"
5. Le fichier enrichi se télécharge automatiquement

## 📊 Exemple

**Fichier d'entrée** (`sample_companies.csv`) :
```csv
Nom,Telephone,Adresse,SIRET
Boulangerie Martin,0145678901,15 Rue de la Paix 75002 Paris,12345678901234
Garage Dupont,0478901234,28 Avenue des Champs 69001 Lyon,
```

**Fichier de sortie** :
```csv
Nom,Telephone,Adresse,SIRET,Forme Juridique
Boulangerie Martin,0145678901,15 Rue de la Paix 75002 Paris,12345678901234,SARL
Garage Dupont,0478901234,28 Avenue des Champs 69001 Lyon,,SAS
```

## 🏗️ Architecture

```
auto_csv/
├── app.py                      # Serveur Flask principal
├── gemini_service.py           # Service d'intégration Gemini AI
├── requirements.txt            # Dépendances Python
├── .env                        # Configuration (non versionné)
├── templates/
│   └── index.html             # Interface utilisateur
├── static/
│   ├── style.css              # Styles CSS
│   └── script.js              # Logique JavaScript
└── sample_companies.csv        # Fichier d'exemple
```

## 🤖 Fonctionnement de l'IA

L'application utilise **Google Gemini AI** avec un prompt optimisé qui :
- Recherche l'entreprise sur societe.com
- Analyse le nom, l'adresse et le SIRET
- Retourne la forme juridique exacte

## 🔒 Sécurité

- ⚠️ **Ne commitez jamais votre fichier `.env`** avec la clé API
- ✅ Les fichiers uploadés sont traités en mémoire (non sauvegardés)
- ✅ Validation des entrées côté serveur et client

## 📝 Limitations

- Taille maximale : **10 MB** par fichier
- Format accepté : **CSV uniquement**
- Rate limiting : Dépend de votre quota API Gemini

## 🛠️ Technologies

- **Backend** : Flask (Python)
- **Frontend** : HTML5, CSS3, JavaScript (Vanilla)
- **IA** : Google Gemini API
- **Design** : Glassmorphism, gradients, animations CSS

## 📄 Licence

Ce projet est open source et disponible sous licence MIT.

## 👨‍💻 Auteur

Développé avec ❤️ par Antigravity AI

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à ouvrir une issue ou une pull request.

---

**Bon enrichissement ! 🚀**
