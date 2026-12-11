[🇫🇷 Lire en Français](context_fr.md) | 🇬🇧 English Version

# Context: Healthcare Cloud Migration

## The Scenario
"HealthPlus" is a hospital group operating in France and Belgium. They have decided to replace their on-premise patient management system with a US-based SaaS CRM (Salesforce) to improve patient engagement. 

## The Privacy Challenge
Patient records contain Protected Health Information (PHI) and Personally Identifiable Information (PII). This is the most sensitive data category under GDPR. 

1. **Data Loss Risk:** If Salesforce is breached, sensitive medical data could be exposed.
2. **Legal Risk:** Transferring data to the US is complex following the Schrems II ruling, which invalidated the previous Privacy Shield.
3. **Regulatory Scrutiny:** The French CNIL and the Belgian DPA are highly active in enforcing GDPR.

## Regulatory and Compliance Constraints
- **GDPR Article 5:** Principles of processing (lawfulness, fairness, transparency, purpose limitation, data minimization).
- **GDPR Article 30:** Requirement to maintain a Record of Processing Activities (RoPA).
- **GDPR Article 35:** Requirement to conduct a DPIA for high-risk processing (e.g., large-scale processing of health data).
- **GDPR Article 44-49:** Rules for transferring personal data to third countries.

## Success Criteria
1. **Data Visibility:** A clear classification scheme that identifies exactly which fields in the CRM contain PII/PHI.
2. **Documentation:** A completed RoPA for the CRM processing activity.
3. **Risk Mitigation:** A DPIA that identifies the risks of using a US cloud provider and proposes mitigations (e.g., encryption at rest with client-managed keys).
4. **Legal Compliance:** A valid Transfer Impact Assessment (TIA) and Standard Contractual Clauses (SCCs) signed with Salesforce.
