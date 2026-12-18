[Lire en Français](context_fr.md) | English Version

# Context: Healthcare Cloud Migration

## Scenario
"HealthPlus" is a fictional hospital group operating in France and Belgium. It is assessing whether to replace parts of its on-premises patient-management environment with a US-based SaaS CRM to support patient engagement. The scenario is an assessment exercise, not an approved procurement decision.

## Privacy and Data-Protection Challenge
Patient records include special-category health data under GDPR Article 9. "PHI" is terminology commonly used under US health-privacy law; it is not a separate GDPR data category.

1. **Confidentiality and security:** A supplier incident or misconfiguration could expose sensitive patient data.
2. **International transfers:** Access to or storage of EU personal data in the United States requires a valid Chapter V GDPR transfer mechanism. Assess whether the importer is covered by a currently valid adequacy decision such as the EU-US Data Privacy Framework; otherwise consider appropriate safeguards such as Standard Contractual Clauses, together with a transfer impact assessment where required.
3. **Regulatory oversight:** The French CNIL and Belgian Data Protection Authority may be relevant depending on the controller's establishment, processing and lead supervisory authority arrangements.

## Regulatory and Compliance Constraints
- **GDPR Article 5:** Principles of processing, including lawfulness, fairness, transparency, purpose limitation and data minimisation.
- **GDPR Article 9:** Conditions for processing special categories of personal data, including health data.
- **GDPR Article 30:** Records of processing activities.
- **GDPR Article 35:** DPIA where processing is likely to result in high risk.
- **GDPR Chapter V (Articles 44–49):** Transfers of personal data to third countries.

## Success Criteria
1. **Data Visibility:** Map CRM fields, data subjects, purposes, data sources, recipients and retention periods.
2. **Documentation:** Complete the relevant record of processing activities and processor assessment.
3. **Risk Mitigation:** Conduct a DPIA that assesses the actual processing, supplier access, sub-processors, security measures and transfer risks.
4. **Transfer Compliance:** Identify and document the valid transfer mechanism for each relevant data flow; do not assume that SCCs are always required or that signing them alone makes a transfer compliant.
5. **Technical Assurance:** Evaluate encryption, key control, access to plaintext during processing, logging, deletion, backup and incident-response capabilities.
