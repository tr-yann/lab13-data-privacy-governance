[Read in English](dpia-methodology_en.md) | Version Française

# Méthodologie d'analyse d'impact relative à la protection des données (AIPD)

## 1. Quand une AIPD est-elle requise ?
En vertu de l'article 35 du RGPD, le responsable du traitement doit réaliser une AIPD avant le traitement lorsque sa nature, sa portée, son contexte et ses finalités sont susceptibles d'engendrer un risque élevé pour les droits et libertés des personnes. Le traitement à grande échelle de données de santé relevant de catégories particulières constitue un indice fort de la nécessité d'une AIPD. L'évaluation doit porter sur le traitement réel et ne peut être remplacée par une simple liste de contrôle générique du fournisseur.

## 2. Méthodologie en quatre étapes

### Étape 1 : Décrire le traitement
- Cartographier les finalités, les personnes concernées, les catégories de données, les sources, les destinataires, les systèmes, les lieux, les durées de conservation et les accès.
- Identifier les rôles de chaque responsable du traitement, responsable conjoint, sous-traitant et sous-traitant ultérieur.
- Dans ce scénario, les données des patients peuvent être consultées ou stockées par un fournisseur SaaS basé aux États-Unis. Distinguer le lieu d'hébergement, les accès du support, la télémétrie, les sauvegardes et les transferts ultérieurs.

### Étape 2 : Évaluer la nécessité et la proportionnalité
- Confirmer la base juridique au titre de l'article 6 et une condition applicable de l'article 9 pour les données de santé.
- Vérifier que chaque champ de données est nécessaire à la finalité déclarée et qu'aucune solution moins intrusive n'est disponible.
- Séparer les soins cliniques du marketing ; ne pas supposer que la base juridique des soins autorise également l'utilisation marketing.

### Étape 3 : Identifier et évaluer les risques
Évaluer les risques pour les personnes, et pas uniquement les pertes pour l'entreprise. Examiner la confidentialité, l'intégrité, la disponibilité, la discrimination, la perte de maîtrise, les accès non autorisés, les défaillances du fournisseur et les accès internationaux. Consigner les hypothèses, les preuves, la probabilité, la gravité et les groupes concernés. Les scores numériques facilitent la priorisation mais ne constituent pas des conclusions juridiques.

### Étape 4 : Définir les mesures et le risque résiduel
Choisir les mesures selon les risques : minimisation, pseudonymisation, chiffrement, gestion des clés, contrôle d'accès, journalisation, gouvernance du fournisseur, limitation de la conservation, réponse aux incidents et procédures testées de suppression et de sortie.

Le chiffrement avec des clés gérées par le client peut réduire certains risques, mais ne garantit pas que le fournisseur n'accède jamais aux données en clair ni que tous les risques d'accès légal soient éliminés. Évaluer l'architecture réelle du produit et les chemins de traitement.

## 3. Avis du DPO et consultation préalable
Le DPO conseille le responsable du traitement sur l'AIPD et en surveille la réalisation. Si l'AIPD indique que le traitement présenterait un risque élevé pour les personnes en l'absence de mesures prises par le responsable du traitement pour atténuer ce risque, celui-ci doit consulter l'autorité de contrôle compétente avant le traitement, conformément à l'article 36 du RGPD. Il s'agit du critère de consultation préalable ; il ne faut pas le confondre avec l'idée que tout risque résiduel élevé après atténuation déclenche automatiquement l'article 36. Le DPO ne se substitue pas au responsable du traitement dans la prise de décision.

Une AIPD n'est pas achevée du seul fait qu'un contrat fournisseur est signé ou qu'un score de risque est réduit. Documenter la décision, les risques résiduels, les responsables, le résultat de la consultation lorsqu'elle est requise et les déclencheurs de réexamen.
