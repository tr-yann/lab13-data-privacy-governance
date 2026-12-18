[Lire en Français](retrospective_fr.md) | English Version

# Retrospective: Lab 13

## What Worked Well
- **Data Classification:** Creating the four tiers (Public to Restricted) made it easy to explain to the IT team exactly which fields needed encryption and DLP.
- **TIA Step-by-Step:** The TIA is complex, but breaking it down into a 5-step process (Mapping, Legal, Risk, Supplementary Measures, Conclusion) provides a clear, defensible methodology for the CNIL.

## What I Would Do Differently
- **Privacy by Design (PbD):** I would add a section on how to anonymize or pseudonymize patient data before it goes to Salesforce. If the data is truly anonymized, it is no longer personal data, and GDPR does not apply. This is the ultimate mitigation.
- **Vendor Assessment:** I would include a section on assessing Salesforce's own security certifications (ISO 27701, SOC 2 Type II).

## Residual Risks
- The US legal landscape is constantly changing. A new executive order or court ruling could invalidate the SCCs again. Continuous legal monitoring is required.
- BYOK encryption only protects data at rest. If the data is decrypted in the Salesforce application to be displayed to a user, it might be exposed in memory.

## Evidence and interpretation note

The healthcare CRM scenario is illustrative. The lawful basis, Article 9 condition, retention schedule, controller roles, transfer mechanism and supervisory authority must be determined for the actual processing. Do not treat pseudonymisation as anonymisation or assume that a supplier certification alone establishes GDPR compliance.
