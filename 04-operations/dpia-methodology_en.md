[🇫🇷 Lire en Français](dpia-methodology_fr.md) | 🇬🇧 English Version

# Data Protection Impact Assessment (DPIA) Methodology

## 1. When is a DPIA Required?
Under GDPR Article 35, a DPIA is mandatory when a processing activity is likely to result in a high risk to the rights and freedoms of natural persons. This includes:
- Large-scale processing of special categories of data (e.g., health data).
- Systematic monitoring of a publicly accessible area.
- Using new technologies (e.g., AI, biometrics).

## 2. The Four-Step Methodology

### Step 1: Description of the Processing
- Map the data flow. Where does the data come from? Where is it stored? Who has access?
- In our scenario, the data flows from the patient (in France) to the Salesforce CRM (hosted in the US).

### Step 2: Necessity and Proportionality Assessment
- Is the processing necessary for the purpose? 
- Is there a less intrusive way to achieve the same result?
- *Example:* Does the CRM really need the patient's exact home address, or would a city-level location suffice for marketing?

### Step 3: Risk Identification and Assessment
Identify risks to the data subjects. For each risk, assess the Likelihood (1-4) and Severity (1-4).
- **Risk 1: Unauthorized Access by US Authorities.** (Likelihood: 3, Severity: 4 = Risk 12 - High)
- **Risk 2: Data Breach at Salesforce.** (Likelihood: 2, Severity: 4 = Risk 8 - Medium)
- **Risk 3: Insider Threat (Employee selling data).** (Likelihood: 2, Severity: 3 = Risk 6 - Medium)

### Step 4: Risk Mitigation Measures
For every High risk, we must put in place a mitigation.
- **Mitigation for Risk 1:** put in place "Bring Your Own Key" (BYOK) encryption. Salesforce stores the data, but HealthPlus holds the encryption keys. If the US government requests data from Salesforce, they get encrypted text.
- **Mitigation for Risk 2:** Enforce MFA and strict RBAC.
- **Mitigation for Risk 3:** put in place DLP and user behavior analytics (UBA).

## 3. DPO Sign-off
If the residual risk (after mitigation) is still high, the DPO must consult the supervisory authority (CNIL) before proceeding. In this scenario, the BYOK encryption reduces the risk to an acceptable level.
