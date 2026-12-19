[Lire en Français](dpia-methodology_fr.md) | English Version

# Data Protection Impact Assessment (DPIA) Methodology

## 1. When is a DPIA Required?
Under GDPR Article 35, the controller must carry out a DPIA before processing where the nature, scope, context and purposes of the processing are likely to result in a high risk to individuals' rights and freedoms. Large-scale processing of special-category health data is a strong indicator that a DPIA is required. The assessment must be specific to the actual processing and cannot be replaced by a generic supplier checklist.

## 2. Four-Step Methodology

### Step 1: Describe the Processing
- Map purposes, data subjects, data categories, sources, recipients, systems, locations, retention and access.
- Identify each controller, joint controller, processor and subprocessor role.
- In this scenario, patient data may be accessed or stored by a US-based SaaS provider. Distinguish hosting location, support access, telemetry, backups and onward transfers.

### Step 2: Assess Necessity and Proportionality
- Confirm the lawful basis under Article 6 and an applicable Article 9 condition for health data.
- Test whether each data field is necessary for the stated purpose and whether a less intrusive alternative is available.
- Separate clinical care from marketing; do not assume that a hospital's care basis also authorises marketing use.

### Step 3: Identify and Assess Risks
Assess risks to individuals, not merely business loss. Consider confidentiality, integrity, availability, discrimination, loss of control, unauthorised access, supplier failure and international access. Record assumptions, evidence, likelihood, severity and affected groups. Numerical scores are prioritisation aids, not legal conclusions.

### Step 4: Identify Measures and Residual Risk
Select measures based on the risk: data minimisation, pseudonymisation, encryption, key management, access controls, logging, supplier governance, retention limits, incident response and tested deletion/exit processes.

Encryption with customer-managed keys can reduce some risks but does not guarantee that the provider never accesses plaintext or that all legal-access risks are eliminated. Assess the actual product architecture and processing paths.

## 3. DPO Advice and Prior Consultation
The DPO advises the controller on the DPIA and monitors its performance. If the DPIA indicates that the processing would result in a high risk to individuals in the absence of measures taken by the controller to mitigate that risk, the controller must consult the competent supervisory authority before processing under GDPR Article 36. This is the prior-consultation test; it should not be confused with a conclusion that any high residual risk after mitigation automatically triggers Article 36. The DPO does not replace the controller as the decision-maker.

A DPIA is not complete merely because a supplier contract is signed or a risk score is reduced. Document the decision, residual risks, owners, consultation outcome where required and review triggers.
