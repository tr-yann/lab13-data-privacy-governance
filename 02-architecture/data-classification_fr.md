[🇬🇧 Read in English](data-classification_en.md) | 🇫🇷 Version Française

# Architecture de Classification des Données

## 1. La Nécessité de la Classification
Vous ne pouvez pas protéger ce que vous ne savez pas que vous possédez. L'Article 5 du RGPD exige la minimisation des données et la limitation des finalités. Pour y parvenir, nous devons classifier les données afin que les contrôles de sécurité appropriés (chiffrement, contrôle d'accès, rétention) soient appliqués automatiquement.

## 2. Les Niveaux de Classification

| Niveau | Étiquette | Définition | Exemples dans le CRM | Contrôles de Sécurité Requis |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 1** | **Public** | Données destinées au grand public. Aucun préjudice en cas de divulgation. | Brochures marketing, adresses de cliniques publiques. | Aucun (hébergement web standard). |
| **Tier 2** | **Interne** | Données à usage interne uniquement. Préjudice mineur en cas de divulgation. | Notes de réunion internes, annuaires du personnel. | SSO, contrôle d'accès standard. |
| **Tier 3** | **Confidentiel (PII)** | Données personnelles permettant d'identifier une personne. Préjudice important en cas de divulgation. | Noms, adresses, numéros de téléphone, adresses email. | Chiffrement au repos et en transit, RBAC, journaux d'audit. |
| **Tier 4** | **Restreint (PHI)** | Données de catégorie spéciale (données de santé, biométrie). Préjudice grave et amendes réglementaires en cas de divulgation. | Diagnostics médicaux, ordonnances, résultats d'analyses, données génétiques. | Chiffrement au niveau du champ (Tokenisation), RBAC strict, MFA, DLP (Data Loss Prevention), aucun transfert transfrontalier sans CCT. |

## 3. Implémentation dans le CRM (Salesforce)
- **Salesforce Shield :** Nous utiliserons Salesforce Shield pour implémenter le chiffrement de plateforme pour tous les champs de Tier 3 et Tier 4.
- **Data Loss Prevention (DLP) :** Nous configurerons des règles DLP pour bloquer l'exportation de données de Tier 4 (PHI) vers des appareils non approuvés ou des adresses email personnelles.
- **Contrôle d'Accès :** Seuls les utilisateurs ayant le rôle "Personnel Médical" peuvent voir les champs de Tier 4. Le rôle "Marketing" ne peut voir que les données de Tier 2 et les données Tier 3 anonymisées.
