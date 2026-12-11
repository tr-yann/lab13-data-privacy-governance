[🇬🇧 Read in English](context_en.md) | 🇫🇷 Version Française

# Contexte : Migration Cloud dans le Secteur de la Santé

## Le Scénario
"HealthPlus" est un groupe hospitalier opérant en France et en Belgique. Il a décidé de remplacer son système de gestion des patients sur site par un CRM SaaS basé aux États-Unis (Salesforce) pour améliorer l'engagement des patients.

## Le Défi de la Vie Privée
Les dossiers des patients contiennent des Informations de Santé Protégées (PHI) et des Informations Personnelles Identifiables (PII). C'est la catégorie de données la plus sensible au titre du RGPD.

1. **Risque de Perte de Données :** Si Salesforce est compromis, des données médicales sensibles pourraient être exposées.
2. **Risque Juridique :** Le transfert de données vers les États-Unis est complexe à la suite de l'arrêt Schrems II, qui a invalidé le précédent Privacy Shield.
3. **Contrôle Réglementaire :** La CNIL française et l'APD belge sont très actives dans l'application du RGPD.

## Contraintes Réglementaires et de Conformité
- **RGPD Article 5 :** Principes de traitement (licéité, loyauté, transparence, limitation des finalités, minimisation des données).
- **RGPD Article 30 :** Obligation de tenir un Registre des Activités de Traitement (RoPA).
- **RGPD Article 35 :** Obligation de mener une AIPD pour les traitements à haut risque (ex: traitement à grande échelle de données de santé).
- **RGPD Article 44-49 :** Règles pour le transfert de données personnelles vers des pays tiers.

## Critères de Succès
1. **Visibilité des Données :** Un schéma de classification clair qui identifie exactement quels champs du CRM contiennent des PII/PHI.
2. **Documentation :** Un RoPA complété pour l'activité de traitement du CRM.
3. **Atténuation des Risques :** Une AIPD qui identifie les risques liés à l'utilisation d'un fournisseur cloud américain et propose des atténuations (ex: chiffrement au repos avec des clés gérées par le client).
4. **Conformité Juridique :** Une Analyse d'Impact des Transferts (TIA) valide et des Clauses Contractuelles Types (CCT) signées avec Salesforce.
