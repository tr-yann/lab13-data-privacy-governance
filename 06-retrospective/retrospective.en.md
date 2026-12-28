[Lire en Français](retrospective_fr.md) | English Version

# Retrospective: Lab 13

## What Worked Well
- **Data Classification:** Creating the four tiers (Public to Restricted) made it easy to explain to the IT team exactly which fields needed encryption and DLP.
- **Transfer impact assessment:** The five-step structure (mapping, legal assessment, risk analysis, supplementary measures and conclusion) is a practical working method. It is not a CNIL-approved methodology; the assessment must reflect the transfer, destination, importer, data and current legal guidance.

## What I Would Do Differently
- **Privacy by Design (PbD):** I would add a section on how to anonymize or pseudonymize patient data before it goes to Salesforce. Where data is rendered irreversibly anonymous so that individuals are no longer identifiable by means reasonably likely to be used, it falls outside the GDPR definition of personal data. This requires a documented re-identification-risk assessment; pseudonymised data remains personal data. Anonymisation is not a universal or automatically appropriate mitigation for every use case.
- **Vendor Assessment:** I would include a section on assessing Salesforce's own security certifications (ISO 27701, SOC 2 Type II).

## Residual Risks
- The US legal landscape is constantly changing. A new executive order or court ruling could invalidate the SCCs again. Continuous legal monitoring is required.
- BYOK encryption only protects data at rest. If the data is decrypted in the Salesforce application to be displayed to a user, it might be exposed in memory.

## Evidence and interpretation note

The healthcare CRM scenario is illustrative. The lawful basis, Article 9 condition, retention schedule, controller roles, transfer mechanism and supervisory authority must be determined for the actual processing. Do not treat pseudonymisation as anonymisation or assume that a supplier certification alone establishes GDPR compliance.
