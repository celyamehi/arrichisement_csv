# 🚀 Application Web - CSV Enrichment

Application web moderne pour enrichir automatiquement vos fichiers CSV avec la forme juridique des entreprises, propulsée par Google Gemini AI.

## ✨ Fonctionnalités

- 📤 **Upload facile** : Glissez-déposez ou sélectionnez votre fichier CSV
- 🤖 **IA Gemini** : Analyse intelligente pour déterminer la forme juridique
- 📥 **Téléchargement automatique** : Récupérez votre fichier enrichi instantanément
- 🎨 **Interface moderne** : Design premium avec animations fluides
- ⚡ **Rapide et fiable** : Traitement optimisé avec gestion d'erreurs

## 📋 Prérequis

- Python 3.8 ou supérieur
- Clé API Google Gemini ([Obtenir une clé](https://makersuite.google.com/app/apikey))

## 🔧 Installation

### 1. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 2. Configuration

Le fichier `.env` est déjà configuré avec votre clé API Gemini.

Si vous devez la modifier :
```env
GEMINI_API_KEY=votre_cle_api_ici
FLASK_ENV=development
MAX_FILE_SIZE_MB=10
```

### 3. Tester le service Gemini

```bash
python gemini_service.py
```

Vous devriez voir :
```
✓ Service Gemini initialisé avec succès
✓ Connexion OK
✓ Forme juridique obtenue: SARL
✅ Tous les tests sont passés !
```

## 🚀 Lancement de l'Application

```bash
python app.py
```

L'application sera accessible sur : **http://localhost:5000**

## 📝 Utilisation

### Format du fichier CSV d'entrée

Votre fichier CSV doit contenir **au minimum** ces colonnes :

| Nom entreprise | Adresse | Numero de siret |
|----------------|---------|-----------------|
| Boulangerie Martin | 15 Rue de la Paix 75002 Paris | 12345678901234 |
| Garage Dupont | 28 Avenue des Champs 69001 Lyon | |

**Colonnes requises :**
- ✅ `Nom entreprise` (obligatoire)
- ✅ `Adresse` (obligatoire)
- ⚪ `Numero de siret` (optionnel)

### Étapes

1. **Ouvrez** l'application dans votre navigateur
2. **Uploadez** votre fichier CSV (glissez-déposez ou cliquez)
3. **Cliquez** sur "Enrichir avec Gemini"
4. **Attendez** le traitement (quelques secondes par entreprise)
5. **Téléchargez** automatiquement le fichier enrichi

### Fichier de sortie

Vous obtiendrez un nouveau CSV avec **toutes vos colonnes originales** + une nouvelle colonne :

| Nom entreprise | Adresse | Numero de siret | **Forme Juridique** |
|----------------|---------|-----------------|---------------------|
| Boulangerie Martin | 15 Rue de la Paix 75002 Paris | 12345678901234 | **SARL** |
| Garage Dupont | 28 Avenue des Champs 69001 Lyon | | **SAS** |

## 📂 Structure du Projet

```
auto_csv/
├── app.py                      # Serveur Flask principal
├── gemini_service.py           # Service d'interaction avec Gemini
├── .env                        # Configuration (clé API)
├── requirements.txt            # Dépendances Python
├── templates/
│   └── index.html             # Interface utilisateur
├── static/
│   ├── style.css              # Styles CSS
│   └── script.js              # Logique JavaScript
└── sample_companies.csv        # Fichier d'exemple
```

## 🧪 Test avec le Fichier d'Exemple

Un fichier `sample_companies.csv` est fourni pour tester l'application :

```bash
# 1. Lancez l'application
python app.py

# 2. Ouvrez http://localhost:5000
# 3. Uploadez sample_companies.csv
# 4. Cliquez sur "Enrichir avec Gemini"
# 5. Téléchargez le résultat
```

## ⚙️ Endpoints API

| Endpoint | Méthode | Description |
|----------|---------|-------------|
| `/` | GET | Page d'accueil |
| `/upload` | POST | Upload et traitement du CSV |
| `/health` | GET | Vérification de l'état du service |

### Exemple d'utilisation de l'API

```bash
curl -X POST http://localhost:5000/upload \
  -F "file=@sample_companies.csv" \
  --output result.csv
```

## 🐛 Dépannage

### Erreur : "GEMINI_API_KEY non trouvée"
- Vérifiez que le fichier `.env` existe
- Vérifiez que la clé API est correctement configurée

### Erreur : "Service Gemini non disponible"
- Testez la connexion : `python gemini_service.py`
- Vérifiez votre connexion Internet
- Vérifiez que votre clé API est valide

### Erreur : "Colonnes requises manquantes"
- Assurez-vous que votre CSV contient les colonnes `Nom entreprise` et `Adresse`
- Vérifiez l'orthographe exacte des noms de colonnes

### Le fichier ne se télécharge pas
- Vérifiez la console du navigateur (F12)
- Essayez avec un fichier plus petit (2-3 lignes)
- Vérifiez les logs du serveur Flask

## 💡 Conseils

- **Gros fichiers** : Pour des fichiers avec plus de 100 lignes, le traitement peut prendre plusieurs minutes
- **Coûts API** : Chaque ligne = 1 appel à Gemini. Surveillez votre quota
- **Précision** : Plus vous fournissez d'informations (SIRET, adresse complète), meilleure sera la précision

## 🔒 Sécurité

- ⚠️ Ne partagez jamais votre clé API Gemini
- ⚠️ Le fichier `.env` ne doit pas être commité sur Git
- ✅ Les fichiers uploadés sont traités en mémoire et ne sont pas sauvegardés

## 📊 Limitations

- Taille maximale du fichier : **10 MB**
- Formats acceptés : **CSV uniquement**
- Rate limiting : Dépend de votre quota API Gemini

## 🆘 Support

En cas de problème :
1. Vérifiez les logs du serveur Flask
2. Testez avec `sample_companies.csv`
3. Vérifiez la connexion Gemini avec `python gemini_service.py`

## 📜 Licence

Développé avec ❤️ par Antigravity AI

---

**Bon enrichissement ! 🚀**
