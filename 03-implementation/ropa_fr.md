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
- **Base légale (art. 6)** | À déterminer et documenter pour chaque finalité et catégorie de traitement. L'article 6(1)(b) peut s'appliquer aux démarches nécessaires à un contrat avec le patient ; il ne doit pas être présumé couvrir toutes les activités cliniques, de facturation, de suivi ou de marketing. L'article 6(1)(d) est limité aux traitements nécessaires à la sauvegarde des intérêts vitaux lorsque ses conditions sont réunies ; il ne constitue pas une base générale pour les soins d'urgence.
- **Base légale pour les données particulières (art. 9)** | L'article 9(2)(h) peut s'appliquer à la fourniture ou à la gestion de soins répondant aux conditions requises, lorsque les conditions de l'article 9(3), notamment le secret professionnel, sont respectées et que le droit de l'Union ou d'un État membre autorise le traitement. Confirmer la condition pour chaque finalité ; ne pas la considérer comme une base générale.
- **Transfert transfrontalier** | Le scénario suppose un accès ou un hébergement aux États-Unis. L'existence et l'adéquation de tout mécanisme de transfert, y compris les CCT et une analyse d'impact du transfert lorsque pertinente, doivent être vérifiées pour les flux réels, les mesures supplémentaires, les transferts ultérieurs et les accès du support à distance. Ne pas présenter ces contrôles comme des preuves achevées sans vérification.
| **Base Légale pour Données Spéciales (Art. 9)** | Prise en charge sanitaire ou sociale (Art. 9(2)(h)). |
| **Destinataires** | Personnel médical, service de facturation, Salesforce (en tant que sous-traitant). |
| **Transfert Transfrontalier** | Oui. Les données sont hébergées aux États-Unis (Salesforce). Les CCT et la TIA sont en place. |
| **Durée de Conservation** | Appliquer une durée documentée par catégorie de dossier et juridiction. Les dossiers des établissements de santé français sont généralement conservés pendant 20 ans à compter du dernier séjour/de la dernière consultation pertinente, sous réserve des exceptions légales ; les durées applicables en Belgique doivent être validées séparément. Les pièces de facturation suivent leurs propres obligations de conservation. Ne pas utiliser le CRM comme dossier clinique de référence sans validation formelle de son rôle et de ses contrôles de conservation. |
| **Mesures de Sécurité** | Chiffrement de la plateforme (Salesforce Shield), RBAC, MFA, journalisation, DLP. |

## 2. Vérification de la Minimisation des Données
Le CRM exige actuellement l'adresse complète du patient pour la facturation. Le service Marketing souhaite ajouter un champ pour les "Loisirs et Centres d'intérêt" afin de personnaliser les campagnes.
- **Décision du DPO :** Rejeté. Les loisirs ne sont pas nécessaires aux soins médicaux et violent le principe de minimisation des données (Art. 5(1)(c)).

