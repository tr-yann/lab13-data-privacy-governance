[🇬🇧 Read in English](dpia-methodology_en.md) | 🇫🇷 Version Française

# Méthodologie d'Analyse d'Impact relative à la Protection des Données (AIPD)

## 1. Quand une AIPD est-elle Requise ?
En vertu de l'Article 35 du RGPD, une AIPD est obligatoire lorsqu'une activité de traitement est susceptible d'engendrer un risque élevé pour les droits et libertés des personnes physiques. Cela inclut :
- Le traitement à grande échelle de catégories spéciales de données (ex: données de santé).
- La surveillance systématique d'une zone accessible au public.
- L'utilisation de nouvelles technologies (ex: IA, biométrie).

## 2. La Méthodologie en Quatre Étapes

### Étape 1 : Description du Traitement
- Cartographier le flux de données. D'où viennent les données ? Où sont-elles stockées ? Qui y a accès ?
- Dans notre scénario, les données circulent du patient (en France) vers le CRM Salesforce (hébergé aux États-Unis).

### Étape 2 : Évaluation de la Nécessité et de la Proportionnalité
- Le traitement est-il nécessaire à la finalité ?
- Existe-t-il un moyen moins intrusif d'atteindre le même résultat ?
- *Exemple :* Le CRM a-t-il vraiment besoin de l'adresse exacte du patient, ou une localisation au niveau de la ville suffirait-elle pour le marketing ?

### Étape 3 : Identification et Évaluation des Risques
Identifier les risques pour les personnes concernées. Pour chaque risque, évaluer la Probabilité (1-4) et la Gravité (1-4).
- **Risque 1 : Accès Non Autorisé par les Autorités Américaines.** (Probabilité : 3, Gravité : 4 = Risque 12 - Élevé)
- **Risque 2 : Violation de Données chez Salesforce.** (Probabilité : 2, Gravité : 4 = Risque 8 - Moyen)
- **Risque 3 : Menace Interne (Employé vendant des données).** (Probabilité : 2, Gravité : 3 = Risque 6 - Moyen)

### Étape 4 : Mesures d'Atténuation des Risques
Pour chaque risque élevé, nous devons mettre en œuvre une atténuation.
- **Atténuation du Risque 1 :** Mettre en œuvre le chiffrement "Bring Your Own Key" (BYOK). Salesforce stocke les données, mais HealthPlus détient les clés de chiffrement. Si le gouvernement américain demande des données à Salesforce, il obtient du texte chiffré.
- **Atténuation du Risque 2 :** Imposer le MFA et un RBAC strict.
- **Atténuation du Risque 3 :** Mettre en œuvre la DLP et l'analyse du comportement des utilisateurs (UBA).

## 3. Validation du DPO
Si le risque résiduel (après atténuation) est encore élevé, le DPO doit consulter l'autorité de contrôle (CNIL) avant de poursuivre. Dans ce scénario, le chiffrement BYOK réduit le risque à un niveau acceptable.
