[Lire en Français](cross-border-transfer_fr.md) | English Version

# Cross-Border Data Transfer Playbook

## 1. Current Legal Framework
The CJEU's 2020 Schrems II judgment invalidated the EU-US Privacy Shield. The European Commission subsequently adopted the EU-US Data Privacy Framework (DPF) adequacy decision on 10 July 2023. A transfer to a US organisation may rely on GDPR Article 45 where the recipient is currently certified under the DPF and the certification covers the relevant data and processing. Verify the recipient's status at the time of transfer; do not assume that every US provider is covered.

Where the recipient is not covered by an applicable adequacy decision, assess an Article 46 transfer tool such as the 2021 Standard Contractual Clauses (SCCs), together with a transfer impact assessment and supplementary measures where required. A processor agreement under Article 28 remains necessary where the recipient acts as a processor, regardless of the transfer mechanism.

## 2. Map the Actual Transfer
- **Exporter:** Identify the EU controller or processor and its establishment.
- **Importer:** Identify the exact US legal entity receiving the data and any onward recipients.
- **Data:** Specify categories, including special-category health data under GDPR Article 9.
- **Access and location:** Map hosting, support access, telemetry, backups, subprocessors and remote administration.
- **Purpose and role:** Confirm controller/processor roles, purposes, instructions and retention.

## 3. Assess the Legal and Practical Environment
- Assess relevant US laws and government-access powers in relation to the specific importer, services and data flows. Do not assume that every US company or every dataset is automatically subject to the same legal access regime.
- Assess the recipient's DPF certification and scope, or the effectiveness of the selected Article 46 safeguards.
- Record the transfer impact assessment, relevant legal developments, technical architecture and any residual risks.

## 4. Supplementary Measures
Select measures that are effective for the actual processing:
- **Encryption:** Customer-managed keys can reduce some risks, but do not guarantee that a SaaS provider cannot access plaintext while providing application functions. Confirm where decryption occurs, who can invoke it, and whether provider personnel or subprocessors can access plaintext.
- **Pseudonymisation and minimisation:** Keep re-identification information under the exporter's control where feasible; transfer only data needed for the service.
- **Access and audit:** Enforce least privilege, strong authentication, access logging, support-access approval and periodic review.
- **Contractual safeguards:** Require transparency about government requests where legally permitted, challenge requests that are unlawful or overbroad where legally available, minimise disclosure and notify the exporter where permitted. Do not promise that a provider can always notify or successfully challenge a request.

If the SaaS provider must process health data in plaintext and effective supplementary measures cannot address the identified risks, consider redesigning the service, limiting the data, using a different provider or not proceeding with the transfer.

## 5. DPO Advice and Controller Decision
The DPO advises the controller; the controller remains accountable for the transfer and processing decision. A DPF adequacy route or SCCs do not establish compliance with the rest of the GDPR. Complete the DPIA where required. If that DPIA indicates that the processing would result in a high risk to individuals in the absence of measures taken by the controller to mitigate that risk, the controller must consult the competent supervisory authority before processing under Article 36. Do not conflate this prior-consultation test with the separate assessment of residual risk after mitigation.

Do not conclude that a transfer can proceed solely because BYOK is enabled or a contract is signed. Document the mechanism, recipient certification or safeguards, technical facts, residual risks, decision owner and review date.
