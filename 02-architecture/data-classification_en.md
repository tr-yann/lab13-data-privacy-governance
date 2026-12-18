[Lire en Français](data-classification_fr.md) | English Version

# Data Classification Architecture

## 1. Purpose
Classification helps determine proportionate security, access, retention and handling controls. GDPR does not define the four internal tiers below; they are an organisational scheme for this case study. Personal data is not automatically a GDPR special category, while health data is a special category under Article 9.

## 2. Illustrative Classification Tiers

| Tier | Label | Definition | Examples in CRM | Baseline controls |
|---|---|---|---|---|
| 1 | Public | Approved for public release. | Public clinic addresses, published service information. | Integrity, availability, change approval and protection against defacement. |
| 2 | Internal | Non-public operational information with limited impact if disclosed. | Internal procedures, staff directory fields not otherwise restricted. | Authenticated access, least privilege, logging and retention controls. |
| 3 | Confidential (personal data) | Personal data requiring protection against unauthorised access or disclosure. | Patient contact details, staff records, customer identifiers. | Encryption in transit and at rest where appropriate, RBAC, audit logging, purpose limitation and retention controls. |
| 4 | Restricted (special-category or highly sensitive data) | Health data and other sensitive information requiring enhanced safeguards. | Diagnoses, prescriptions, laboratory results, genetic data; biometric data only where processed for the purpose of uniquely identifying a person. | Strict role-based access, MFA, strong audit trails, data minimisation, encryption and key-management controls, export restrictions and documented transfer safeguards. |

## 3. Implementation Considerations for a SaaS CRM
- **Encryption:** Assess the product's actual encryption capabilities, key ownership, key rotation, backup coverage and whether the provider can access plaintext during application processing. Customer-managed keys do not, by themselves, eliminate all provider or government-access risks.
- **Data Loss Prevention:** Apply export controls and monitoring to sensitive records, with a controlled exception process for legitimate clinical and operational workflows.
- **Access Control:** Grant access by job function and care relationship, not merely by broad department labels. Review emergency access and record each use.
- **Transfers:** Use a valid GDPR Chapter V transfer mechanism for each relevant transfer. SCCs are one possible safeguard, not the only possible mechanism.
