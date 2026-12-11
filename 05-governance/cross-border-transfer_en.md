[🇫🇷 Lire en Français](cross-border-transfer_fr.md) | 🇬🇧 English Version

# Cross-Border Data Transfer Playbook

## 1. The Schrems II Challenge
In 2020, the Court of Justice of the European Union (CJEU) invalidated the EU-US Privacy Shield. This means that transferring personal data to the US is no longer automatically legal. The CJEU ruled that US surveillance laws (like FISA 702) do not provide sufficient privacy guarantees for EU citizens.

## 2. The Legal Mechanism: Standard Contractual Clauses (SCCs)
To transfer data to Salesforce (US), HealthPlus must sign the 2021 Standard Contractual Clauses (SCCs) with them. However, signing the SCCs is not enough. We must also conduct a Transfer Impact Assessment (TIA).

## 3. The Transfer Impact Assessment (TIA)

### Step 1: Map the Transfer
- **Exporter:** HealthPlus (France)
- **Importer:** Salesforce (US)
- **Data:** Patient names, addresses, and medical diagnoses (PHI).

### Step 2: Identify the Legal Framework in the Destination Country
- **US Law:** FISA Section 702 and Executive Order 12333 allow US intelligence agencies to access data held by US companies (like Salesforce) without a warrant.

### Step 3: Assess the Risk
- Because Salesforce is a US company, it is subject to FISA 702. The US government could theoretically compel Salesforce to hand over the unencrypted patient data. This poses a high risk to the fundamental rights of EU patients.

### Step 4: put in place Supplementary Measures
To mitigate the risk, we must put in place technical measures that make the data unintelligible to US authorities.
- **Supplementary Measure 1 (Technical):** BYOK (Bring Your Own Key). HealthPlus holds the encryption keys on-premise in France. Salesforce only sees encrypted blobs.
- **Supplementary Measure 2 (Organizational):** put in place a "Challenge Policy". If Salesforce receives a government request for data, they must challenge it in court and notify HealthPlus immediately.

### Step 5: DPO Conclusion
Because we have put in placeed BYOK encryption, even if the US government compels Salesforce to hand over the data, they will only receive encrypted text. The transfer can proceed.
