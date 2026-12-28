# Lab 13: Data Privacy Governance and Protection

[English](#english-version) | [Français](#french-version)

<a id="english-version"></a>

English Version (Scroll down for French Version)

## Business Problem
A European healthcare provider is moving patient records to a cloud-based CRM (Salesforce) hosted in the United States. The Data Protection Officer (DPO) and the CISO need to ensure that the data is classified, the processing is documented, the risks are assessed, and the cross-border transfer is legally compliant with GDPR and the Schrems II ruling.

## Key Features
- **Data Classification:** Defining the taxonomy of data (Public, Internal, Confidential, PII/PHI) and the controls required for each tier.
- **Record of Processing Activities (RoPA):** Building the mandatory Article 30 register.
- **Data Protection Impact Assessment (DPIA):** A methodology to assess high-risk processing.
- **Cross-Border Transfers:** Applying Standard Contractual Clauses (SCCs) and Transfer Impact Assessments (TIAs) for US transfers.

## Processor breach notification and controller assessment

- [Processor breach escalation (EN)](04-operations/processor-breach-escalation_en.md)
- [Notification des violations par les sous-traitants (FR)](04-operations/notification-sous-traitant-violation_fr.md)

## Advanced implementation / Implémentation avancée

- [Cross-border transfer assurance model (EN/FR)](05-governance/transfer-assurance-model_en_fr.md)
- Deterministic evidence-gate engine and automated tests: `03-implementation/transfer_assurance.py`, `tests/test_transfer_assurance.py`.

## Repository Structure
- `01-context/`: The healthcare cloud migration scenario.
- `02-architecture/`: Data classification and control matrix.
- `03-implementation/`: The RoPA template.
- `04-operations/`: The DPIA methodology.
- `05-governance/`: Cross-border transfer playbook (SCCs and TIA).

---

<details>
<summary><b>Cliquez ici pour lire la version française</b></summary>

<br>

<a id="french-version"></a>
# Lab 13 : Gouvernance et Protection de la Vie Privée des Données

## Le Problème Métier
Un fournisseur de soins de santé européen migre les dossiers de ses patients vers un CRM basé sur le cloud (Salesforce) hébergé aux États-Unis. Le Délégué à la Protection des Données (DPO) et le CISO doivent s'assurer que les données sont classifiées, que le traitement est documenté, que les risques sont évalués et que le transfert transfrontalier est légalement conforme au RGPD et à l'arrêt Schrems II.

## Fonctionnalités Clés
- **Classification des Données :** Définition de la taxonomie des données (Publique, Interne, Confidentielle, PII/PHI) et des contrôles requis pour chaque niveau.
- **Registre des Activités de Traitement (RoPA) :** Construction du registre obligatoire de l'Article 30.
- **Analyse d'Impact relative à la Protection des Données (AIPD) :** Une méthodologie pour évaluer les traitements à haut risque.
- **Transferts Transfrontaliers :** Application des Clauses Contractuelles Types (CCT) et des Analyses d'Impact des Transferts (TIA) pour les transferts vers les États-Unis.

## Structure du Répertoire
- `01-context/` : Le scénario de migration cloud dans le secteur de la santé.
- `02-architecture/` : Classification des données et matrice de contrôle.
- `03-implementation/` : Le modèle de RoPA.
- `04-operations/` : La méthodologie d'AIPD.
- `05-governance/` : Playbook de transfert transfrontalier (CCT et TIA).

</details>

## Advanced threat and resilience assurance / Assurance des menaces et de la résilience

- [Advanced threat and resilience assurance (EN/FR)](docs/ADVANCED_THREAT_AND_RESILIENCE_ASSURANCE_EN_FR.md)


## Governance and assurance work product / Livrable de gouvernance et d'assurance

- [privacy governance and transfer assurance (EN/FR)](05-governance/privacy-governance-and-transfer-assurance_en_fr.md)


## Scenario status / Statut du scénario

The healthcare provider, patient records, CRM migration and transfer scenario are fictional. The templates illustrate an assessment approach and do not establish the lawfulness of any real transfer, processing activity or supplier arrangement.

Le prestataire de santé, les dossiers patients, la migration CRM et le scénario de transfert sont fictifs. Les modèles illustrent une démarche d’évaluation et n’établissent pas la licéité d’un transfert, d’un traitement ou d’un dispositif fournisseur réel.
