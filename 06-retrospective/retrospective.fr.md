[Read in English](retrospective_en.md) | Version Française

# Retour d'Expérience : Lab 13

## Ce qui a bien fonctionné
- **Classification des Données :** La création des quatre niveaux (de Public à Restreint) a facilité l'explication à l'équipe IT des champs qui nécessitaient un chiffrement et une DLP.
- **Évaluation de l'impact du transfert :** La structure en cinq étapes (cartographie, analyse juridique, analyse des risques, mesures supplémentaires et conclusion) constitue une méthode de travail pratique. Il ne s'agit pas d'une méthodologie approuvée par la CNIL ; l'évaluation doit tenir compte du transfert, de la destination, de l'importateur, des données et des orientations juridiques en vigueur.

## Ce que je ferais différemment
- **Privacy by Design (PbD) :** J'ajouterais une section sur la façon d'anonymiser ou de pseudonymiser les données des patients avant qu'elles ne soient envoyées à Salesforce. Lorsque les données sont rendues irréversiblement anonymes, de sorte que les personnes ne sont plus identifiables par des moyens raisonnablement susceptibles d’être utilisés, elles sortent de la définition des données à caractère personnel du RGPD. Cela exige une évaluation documentée du risque de réidentification ; les données pseudonymisées restent des données personnelles. L’anonymisation n’est pas une mesure universelle ni automatiquement adaptée à tous les cas d’usage.
- **Évaluation du Fournisseur :** J'inclurais une section sur l'évaluation des propres certifications de sécurité de Salesforce (ISO 27701, SOC 2 Type II).

## Risques Résiduels
- Le paysage juridique américain est en constante évolution. Un nouveau décret exécutif ou une nouvelle décision de justice pourrait à nouveau invalider les CCT. Une veille juridique continue est nécessaire.
- Le chiffrement BYOK ne protège que les données au repos. Si les données sont déchiffrées dans l'application Salesforce pour être affichées à un utilisateur, elles pourraient être exposées en mémoire.

## Note sur les preuves et l'interprétation

Le scénario CRM santé est illustratif. La base juridique, la condition de l'article 9, la durée de conservation, les rôles de responsable du traitement, le mécanisme de transfert et l'autorité de contrôle doivent être déterminés pour le traitement réel. Ne pas assimiler la pseudonymisation à l'anonymisation ni considérer qu'une certification fournisseur suffit à établir la conformité au RGPD.
