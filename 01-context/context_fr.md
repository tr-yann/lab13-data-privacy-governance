[Read in English](context_en.md) | Version Française

# Contexte : Migration cloud dans le secteur de la santé

## Scénario
« HealthPlus » est un groupe hospitalier fictif opérant en France et en Belgique. Il étudie le remplacement de certaines composantes de son environnement de gestion des patients sur site par un CRM SaaS basé aux États-Unis afin d'améliorer la relation avec les patients. Il s'agit d'un exercice d'évaluation et non d'une décision d'achat approuvée.

## Défi relatif à la vie privée et à la protection des données
Les dossiers des patients comprennent des données de santé relevant des catégories particulières de données au sens de l'article 9 du RGPD. Le terme « PHI » est couramment utilisé dans le cadre du droit américain relatif à la santé ; il ne constitue pas une catégorie distincte au titre du RGPD.

1. **Confidentialité et sécurité :** un incident chez le fournisseur ou une mauvaise configuration pourrait exposer des données sensibles de patients.
2. **Transferts internationaux :** l'accès à des données personnelles de l'UE depuis les États-Unis ou leur stockage aux États-Unis exige un mécanisme de transfert valable au titre du chapitre V du RGPD. Vérifier si l'importateur relève d'une décision d'adéquation actuellement valide, telle que le cadre UE–États-Unis de protection des données ; à défaut, examiner des garanties appropriées telles que les clauses contractuelles types, accompagnées d'une analyse d'impact du transfert lorsque celle-ci est requise.
3. **Supervision réglementaire :** la CNIL et l'Autorité de protection des données belge peuvent être concernées selon l'établissement du responsable de traitement, les traitements effectués et les règles de compétence de l'autorité chef de file.

## Contraintes réglementaires et conformité
- **RGPD, article 5 :** principes du traitement, notamment licéité, loyauté, transparence, limitation des finalités et minimisation des données.
- **RGPD, article 9 :** conditions applicables au traitement des catégories particulières de données, notamment les données de santé.
- **RGPD, article 30 :** registre des activités de traitement.
- **RGPD, article 35 :** AIPD lorsque le traitement est susceptible d'engendrer un risque élevé.
- **RGPD, chapitre V (articles 44 à 49) :** transferts de données personnelles vers des pays tiers.

## Critères de réussite
1. **Visibilité des données :** cartographier les champs CRM, les personnes concernées, les finalités, les sources, les destinataires et les durées de conservation.
2. **Documentation :** compléter le registre des activités de traitement pertinent et l'évaluation du sous-traitant.
3. **Atténuation des risques :** réaliser une AIPD évaluant les traitements réels, les accès du fournisseur, les sous-traitants ultérieurs, les mesures de sécurité et les risques de transfert.
4. **Conformité des transferts :** identifier et documenter le mécanisme de transfert valable pour chaque flux concerné ; ne pas présumer que les CCT sont toujours obligatoires ni que leur seule signature rend un transfert conforme.
5. **Assurance technique :** évaluer le chiffrement, la maîtrise des clés, les accès aux données en clair pendant leur traitement, la journalisation, la suppression, les sauvegardes et la réponse aux incidents.
