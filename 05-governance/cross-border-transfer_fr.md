[🇬🇧 Read in English](cross-border-transfer_en.md) | 🇫🇷 Version Française

# Playbook de Transfert Transfrontalier de Données

## 1. Le Défi de Schrems II
En 2020, la Cour de Justice de l'Union Européenne (CJUE) a invalidé le Bouclier de Protection des Données UE-États-Unis (Privacy Shield). Cela signifie que le transfert de données personnelles vers les États-Unis n'est plus automatiquement légal. La CJUE a statué que les lois de surveillance américaines (comme la FISA 702) n'offrent pas de garanties de vie privée suffisantes pour les citoyens de l'UE.

## 2. Le Mécanisme Juridique : Clauses Contractuelles Types (CCT)
Pour transférer des données à Salesforce (États-Unis), HealthPlus doit signer les Clauses Contractuelles Types (CCT) de 2021 avec eux. Cependant, signer les CCT ne suffit pas. Nous devons également mener une Analyse d'Impact des Transferts (TIA).

## 3. L'Analyse d'Impact des Transferts (TIA)

### Étape 1 : Cartographier le Transfert
- **Exportateur :** HealthPlus (France)
- **Importateur :** Salesforce (États-Unis)
- **Données :** Noms des patients, adresses et diagnostics médicaux (PHI).

### Étape 2 : Identifier le Cadre Juridique dans le Pays de Destination
- **Loi Américaine :** La Section 702 de la FISA et le Décret Exécutif 12333 permettent aux agences de renseignement américaines d'accéder aux données détenues par des entreprises américaines (comme Salesforce) sans mandat.

### Étape 3 : Évaluer le Risque
- Parce que Salesforce est une entreprise américaine, elle est soumise à la FISA 702. Le gouvernement américain pourrait théoriquement contraindre Salesforce à remettre les données non chiffrées des patients. Cela pose un risque élevé pour les droits fondamentaux des patients de l'UE.

### Étape 4 : Mettre en Œuvre des Mesures Supplémentaires
Pour atténuer le risque, nous devons mettre en œuvre des mesures techniques qui rendent les données inintelligibles pour les autorités américaines.
- **Mesure Supplémentaire 1 (Technique) :** BYOK (Bring Your Own Key). HealthPlus détient les clés de chiffrement sur site en France. Salesforce ne voit que des blocs chiffrés.
- **Mesure Supplémentaire 2 (Organisationnelle) :** Mettre en œuvre une "Politique de Contestation". Si Salesforce reçoit une demande gouvernementale de données, elle doit la contester en justice et notifier immédiatement HealthPlus.

### Étape 5 : Conclusion du DPO
Parce que nous avons mis en œuvre le chiffrement BYOK, même si le gouvernement américain contraint Salesforce à remettre les données, il ne recevra que du texte chiffré. Le transfert peut avoir lieu.
