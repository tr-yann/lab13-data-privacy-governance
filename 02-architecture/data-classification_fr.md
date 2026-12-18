[Read in English](data-classification_en.md) | Version Française

# Architecture de classification des données

## 1. Objectif
La classification permet de définir des contrôles proportionnés de sécurité, d'accès, de conservation et de traitement. Le RGPD ne définit pas les quatre niveaux internes ci-dessous ; il s'agit d'un schéma organisationnel utilisé dans ce cas d'étude. Toute donnée personnelle n'est pas automatiquement une catégorie particulière au sens du RGPD, tandis que les données de santé relèvent de l'article 9.

## 2. Niveaux de classification illustratifs

| Niveau | Étiquette | Définition | Exemples dans le CRM | Contrôles de base |
|---|---|---|---|---|
| 1 | Public | Information approuvée pour diffusion publique. | Adresses publiques des cliniques, informations publiées sur les services. | Intégrité, disponibilité, approbation des changements et protection contre la défiguration. |
| 2 | Interne | Information opérationnelle non publique dont la divulgation aurait un impact limité. | Procédures internes, champs d'annuaire du personnel qui ne sont pas soumis à une restriction supérieure. | Accès authentifié, moindre privilège, journalisation et règles de conservation. |
| 3 | Confidentiel (données personnelles) | Données personnelles nécessitant une protection contre les accès ou divulgations non autorisés. | Coordonnées des patients, dossiers du personnel, identifiants clients. | Chiffrement en transit et au repos lorsque pertinent, RBAC, journalisation, limitation des finalités et règles de conservation. |
| 4 | Restreint (catégories particulières ou données très sensibles) | Données de santé et autres informations sensibles nécessitant des garanties renforcées. | Diagnostics, prescriptions, résultats d'analyses, données génétiques ; données biométriques uniquement lorsqu'elles sont traitées aux fins d'identifier une personne de manière unique. | Accès strict par rôle, MFA, pistes d'audit robustes, minimisation des données, chiffrement et gestion des clés, restrictions d'export et garanties de transfert documentées. |

## 3. Considérations de mise en œuvre pour un CRM SaaS
- **Chiffrement :** évaluer les capacités réelles du produit, la propriété des clés, leur rotation, la couverture des sauvegardes et la possibilité pour le fournisseur d'accéder aux données en clair pendant le traitement applicatif. Les clés gérées par le client ne suppriment pas, à elles seules, tous les risques d'accès du fournisseur ou des autorités.
- **Prévention des fuites de données :** appliquer des contrôles d'export et une surveillance des dossiers sensibles, avec une procédure d'exception contrôlée pour les activités cliniques et opérationnelles légitimes.
- **Contrôle d'accès :** accorder les accès selon les fonctions et la relation de soins, et non uniquement selon de larges catégories de départements. Revoir les accès d'urgence et consigner chaque utilisation.
- **Transferts :** utiliser un mécanisme valable au titre du chapitre V du RGPD pour chaque transfert concerné. Les CCT constituent une garantie possible, mais pas le seul mécanisme envisageable.
