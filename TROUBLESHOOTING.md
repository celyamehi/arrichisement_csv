# 🔧 Dépannage du Workflow n8n

## ❌ Problèmes Constatés

Votre fichier de sortie `companies_with_legal_form.csv` montre :
1. **Toutes les lignes sont identiques** (seulement "Boulangerie Martin")
2. **La colonne "Forme Juridique" est vide**
3. **Les autres entreprises manquent**

## 🔍 Causes Possibles

### 1. Le nœud "Convert to JSON" ne traite qu'une seule ligne
**Solution** : Vérifiez dans n8n que le nœud "Convert to JSON" affiche bien 5 items (pas 1 seul)

### 2. Le nœud "Basic LLM Chain" ne s'exécute pas correctement
**Solution** : Vérifiez les logs d'exécution dans n8n pour voir si Gemini répond

### 3. Le nœud "Add Legal Form Column" ne récupère pas les bonnes données
**Solution** : Utilisez `workflow_v2.json` qui simplifie cette partie

## ✅ Comment Déboguer dans n8n

### Étape 1 : Vérifier chaque nœud
1. Exécutez le workflow en mode "Execute Workflow"
2. Cliquez sur chaque nœud pour voir les données
3. Vérifiez le nombre d'items à chaque étape :
   - **Convert to JSON** : devrait montrer 5 items
   - **Basic LLM Chain** : devrait montrer 5 items avec les réponses de Gemini
   - **Add Legal Form Column** : devrait montrer 5 items avec toutes les colonnes

### Étape 2 : Vérifier les expressions
Dans le nœud **"Add Legal Form Column"**, vérifiez que les expressions sont correctes :

```javascript
// Pour récupérer les données originales
{{ $json["Nom entreprise"] }}
{{ $json["Adresse"] }}
{{ $json["Numero de siret"] }}

// Pour récupérer la réponse de Gemini
{{ $json.output }}
```

### Étape 3 : Tester avec un seul item
1. Créez un fichier CSV avec **une seule ligne** :
```csv
Nom entreprise,Adresse,Numero de siret
Boulangerie Martin,15 Rue de la Paix 75002 Paris,12345678901234
```
2. Exécutez le workflow
3. Vérifiez que la forme juridique apparaît

## 🆕 Workflow v2 Simplifié

J'ai créé `workflow_v2.json` qui :
- ✅ Supprime le nœud "Merge" (source de confusion)
- ✅ Récupère directement les données du LLM Chain
- ✅ Utilise des expressions plus simples

### Différence clé dans "Add Legal Form Column"
**Ancienne version** (avec Merge) :
```javascript
{{ $input.first().json["Nom entreprise"] }}  // ❌ Complexe
{{ $input.last().json.output }}              // ❌ Complexe
```

**Nouvelle version** (sans Merge) :
```javascript
{{ $json["Nom entreprise"] }}  // ✅ Simple
{{ $json.output }}             // ✅ Simple
```

## 🚀 Prochaines Étapes

### Option A : Utiliser workflow_v2.json
1. Importez `workflow_v2.json` dans n8n
2. Supprimez l'ancien fichier de sortie
3. Exécutez le nouveau workflow
4. Vérifiez le résultat

### Option B : Utiliser un script Python
Si n8n continue à poser problème, je peux créer un script Python qui :
- Lit le CSV
- Appelle l'API Gemini pour chaque ligne
- Crée un nouveau CSV avec toutes les colonnes + forme juridique
- **Avantage** : Plus de contrôle et débogage plus facile

## 📊 Résultat Attendu

Votre fichier devrait ressembler à :
```csv
Nom entreprise,Adresse,Numero de siret,Forme Juridique
Boulangerie Martin,15 Rue de la Paix 75002 Paris,12345678901234,SARL
Garage Dupont,28 Avenue des Champs 69001 Lyon,,SAS
Pharmacie Leclerc,42 Boulevard Victor Hugo 33000 Bordeaux,98765432109876,SELARL
Café des Arts,7 Place de la République 59000 Lille,,SAS
Restaurant Le Gourmet,103 Rue Saint-Honoré 75001 Paris,45678912345678,SARL
```

## 💡 Conseil Important

Dans n8n, le nœud **"Spreadsheet File"** en mode "To File" doit recevoir **tous les items** en une seule fois. Si vous voyez seulement 1 item au lieu de 5, c'est là le problème !

Vérifiez que vous n'avez pas activé l'option "Execute Once" quelque part dans le workflow.
