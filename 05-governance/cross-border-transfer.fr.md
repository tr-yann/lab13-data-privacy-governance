[Read in English](cross-border-transfer_en.md) | Version Française

# Playbook de transfert transfrontalier de données

## 1. Cadre juridique actuel
L'arrêt Schrems II de la CJUE, rendu en 2020, a invalidé le Privacy Shield UE-États-Unis. La Commission européenne a ensuite adopté, le 10 juillet 2023, la décision d'adéquation relative au cadre UE-États-Unis de protection des données (DPF). Un transfert vers une organisation américaine peut s'appuyer sur l'article 45 du RGPD lorsque le destinataire est actuellement certifié au titre du DPF et que cette certification couvre les données et le traitement concernés. Vérifier le statut du destinataire au moment du transfert ; ne pas supposer que tout fournisseur américain est couvert.

Lorsque le destinataire ne relève pas d'une décision d'adéquation applicable, examiner un outil de transfert prévu à l'article 46, tel que les clauses contractuelles types (CCT) de 2021, accompagné d'une analyse d'impact du transfert et de mesures supplémentaires lorsque cela est nécessaire. Un contrat de sous-traitance au titre de l'article 28 demeure nécessaire lorsque le destinataire agit en qualité de sous-traitant, quel que soit le mécanisme de transfert.

## 2. Cartographier le transfert réel
- **Exportateur :** identifier le responsable du traitement ou le sous-traitant établi dans l'UE.
- **Importateur :** identifier l'entité juridique américaine qui reçoit effectivement les données et les éventuels destinataires ultérieurs.
- **Données :** préciser les catégories, notamment les données de santé relevant de l'article 9 du RGPD.
- **Accès et localisation :** cartographier l'hébergement, les accès du support, la télémétrie, les sauvegardes, les sous-traitants ultérieurs et l'administration à distance.
- **Finalité et rôle :** confirmer les rôles de responsable/sous-traitant, les finalités, les instructions et les durées de conservation.

## 3. Évaluer l'environnement juridique et opérationnel
- Évaluer les lois américaines et les pouvoirs d'accès des autorités au regard de l'importateur, des services et des flux de données concernés. Ne pas supposer que toutes les entreprises américaines ou tous les jeux de données relèvent automatiquement du même régime d'accès légal.
- Vérifier la certification DPF du destinataire et son périmètre, ou l'efficacité des garanties retenues au titre de l'article 46.
- Consigner l'analyse d'impact du transfert, les évolutions juridiques pertinentes, l'architecture technique et les risques résiduels.

## 4. Mesures supplémentaires
Sélectionner des mesures efficaces au regard du traitement réel :
- **Chiffrement :** les clés gérées par le client peuvent réduire certains risques, mais ne garantissent pas qu'un fournisseur SaaS ne puisse pas accéder aux données en clair lorsqu'il fournit les fonctions applicatives. Vérifier où le déchiffrement intervient, qui peut le déclencher et si le personnel du fournisseur ou ses sous-traitants ultérieurs peuvent accéder aux données en clair.
- **Pseudonymisation et minimisation :** conserver, lorsque cela est possible, les informations de réidentification sous le contrôle de l'exportateur ; ne transférer que les données nécessaires au service.
- **Accès et audit :** imposer le moindre privilège, une authentification forte, la journalisation des accès, l'approbation des accès de support et des revues périodiques.
- **Garanties contractuelles :** exiger la transparence sur les demandes gouvernementales lorsque la loi le permet, contester les demandes illégales ou excessives lorsque cela est juridiquement possible, limiter les divulgations et notifier l'exportateur lorsque cela est autorisé. Ne pas promettre que le fournisseur pourra toujours notifier ou contester avec succès une demande.

Si le fournisseur SaaS doit traiter des données de santé en clair et que des mesures supplémentaires efficaces ne permettent pas de répondre aux risques identifiés, envisager de revoir le service, de limiter les données, de choisir un autre fournisseur ou de ne pas procéder au transfert.

## 5. Avis du DPO et décision du responsable du traitement
Le DPO conseille le responsable du traitement ; ce dernier demeure responsable de la décision relative au transfert et au traitement. Le recours au DPF ou aux CCT ne démontre pas la conformité à l'ensemble du RGPD. Réaliser l'AIPD lorsqu'elle est requise. Si cette AIPD indique que le traitement présenterait un risque élevé pour les personnes en l'absence de mesures prises par le responsable du traitement pour atténuer ce risque, celui-ci doit consulter l'autorité de contrôle compétente avant le traitement, conformément à l'article 36. Ne pas confondre ce critère de consultation préalable avec l'évaluation distincte du risque résiduel après atténuation.

Ne pas conclure qu'un transfert peut avoir lieu au seul motif que BYOK est activé ou qu'un contrat est signé. Documenter le mécanisme, la certification du destinataire ou les garanties, les éléments techniques, les risques résiduels, le décideur et la date de réexamen.
