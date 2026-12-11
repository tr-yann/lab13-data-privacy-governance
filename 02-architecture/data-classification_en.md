[🇫🇷 Lire en Français](data-classification_fr.md) | 🇬🇧 English Version

# Data Classification Architecture

## 1. The Need for Classification
You cannot protect what you don't know you have. GDPR Article 5 requires data minimization and purpose limitation. To achieve this, we must classify data so that the correct security controls (encryption, access control, retention) are applied automatically.

## 2. The Classification Tiers

| Tier | Label | Definition | Examples in CRM | Security Controls Required |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 1** | **Public** | Data intended for the general public. No harm if disclosed. | Marketing brochures, public clinic addresses. | None (standard web hosting). |
| **Tier 2** | **Internal** | Data for internal use only. Minor harm if disclosed. | Internal meeting notes, staff directories. | SSO, standard access control. |
| **Tier 3** | **Confidential (PII)** | Personal data that can identify a person. Significant harm if disclosed. | Names, addresses, phone numbers, email addresses. | Encryption at rest and in transit, RBAC, audit logs. |
| **Tier 4** | **Restricted (PHI)** | Special category data (Health data, biometrics). Severe harm and regulatory fines if disclosed. | Medical diagnoses, prescriptions, lab results, genetic data. | Field-level encryption (Tokenization), strict RBAC, MFA, DLP (Data Loss Prevention), no cross-border transfer without SCCs. |

## 3. put in placeation in the CRM (Salesforce)
- **Salesforce Shield:** We will use Salesforce Shield to put in place Platform Encryption for all Tier 3 and Tier 4 fields.
- **Data Loss Prevention (DLP):** We will configure DLP rules to block the export of Tier 4 data (PHI) to unapproved devices or personal email addresses.
- **Access Control:** Only users with the "Medical Staff" role can view Tier 4 fields. The "Marketing" role can only see Tier 2 and anonymized Tier 3 data.
