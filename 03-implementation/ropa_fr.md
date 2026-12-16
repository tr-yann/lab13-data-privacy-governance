[Read in English](ropa_en.md) | Version Française

# Registre des Activités de Traitement (RoPA) - Article 30 du RGPD

## 1. Activité de Traitement : Gestion de la Relation Patient (CRM)

| Champ | Description |
| :--- | :--- |
| **Nom de l'Activité de Traitement** | Gestion de la Relation Patient |
| **Responsable du Traitement** | Groupe HealthPlus (France & Belgique) |
| **Sous-traitant** | Salesforce (États-Unis) |
| **Finalité du Traitement** | Gestion des rendez-vous des patients, envoi de suivis post-soins et stockage de l'historique médical pour de futures consultations. |
| **Catégories de Personnes Concernées** | Patients (y compris mineurs et adultes vulnérables). |
| **Catégories de Données Personnelles** | Données d'identité (Nom, Date de naissance), Données de contact (Téléphone, Email), Données médicales (Diagnostics, Ordonnances), Données financières (Facturation). |
| **Catégories Spéciales (Art. 9)** | Oui. Les données de santé (PHI) sont traitées. |
| **Base Légale (Art. 6)** | Exécution d'un contrat (Art. 6(1)(b)) et Intérêts vitaux (Art. 6(1)(d)) pour les soins d'urgence. |
| **Base Légale pour Données Spéciales (Art. 9)** | Prise en charge sanitaire ou sociale (Art. 9(2)(h)). |
| **Destinataires** | Personnel médical, service de facturation, Salesforce (en tant que sous-traitant). |
| **Transfert Transfrontalier** | Oui. Les données sont hébergées aux États-Unis (Salesforce). Les CCT et la TIA sont en place. |
| **Durée de Conservation** | Appliquer une durée documentée par catégorie de dossier et juridiction. Les dossiers des établissements de santé français sont généralement conservés pendant 20 ans à compter du dernier séjour/de la dernière consultation pertinente, sous réserve des exceptions légales ; les durées applicables en Belgique doivent être validées séparément. Les pièces de facturation suivent leurs propres obligations de conservation. Ne pas utiliser le CRM comme dossier clinique de référence sans validation formelle de son rôle et de ses contrôles de conservation. |
| **Mesures de Sécurité** | Chiffrement de la plateforme (Salesforce Shield), RBAC, MFA, journalisation, DLP. |

## 2. Vérification de la Minimisation des Données
Le CRM exige actuellement l'adresse complète du patient pour la facturation. Le service Marketing souhaite ajouter un champ pour les "Loisirs et Centres d'intérêt" afin de personnaliser les campagnes.
- **Décision du DPO :** Rejeté. Les loisirs ne sont pas nécessaires aux soins médicaux et violent le principe de minimisation des données (Art. 5(1)(c)).

