[Lire en Français](ropa_fr.md) | English Version

# Record of Processing Activities (RoPA) - GDPR Article 30

## 1. Processing Activity: Patient Relationship Management (CRM)

| Field | Description |
| :--- | :--- |
| **Processing Activity Name** | Patient Relationship Management |
| **Controller** | HealthPlus Group (France & Belgium) |
| **Processor** | Salesforce (US) |
| **Purpose of Processing** | Managing patient appointments, sending post-care follow-ups, and storing medical history for future consultations. |
| **Categories of Data Subjects** | Patients (including minors and vulnerable adults). |
| **Categories of Personal Data** | Identity data (Name, DOB), Contact data (Phone, Email), Medical Data (Diagnoses, Prescriptions), Financial data (Billing). |
| **Special Categories (Art. 9)** | Yes. Health data (PHI) is processed. |
| **Legal Basis (Art. 6)** | Performance of a contract (Art. 6(1)(b)) and Vital interests (Art. 6(1)(d)) for emergency care. |
| **Legal Basis for Special Data (Art. 9)** | Provision of health or social care (Art. 9(2)(h)). |
| **Recipients** | Medical staff, billing department, Salesforce (as processor). |
| **Cross-Border Transfer** | Yes. Data is hosted in the US (Salesforce). SCCs and TIA are in place. |
| **Retention Period** | Apply a documented schedule by record category and jurisdiction. French healthcare-establishment records are generally retained for 20 years from the last relevant stay/consultation, subject to statutory exceptions; Belgian records require a separately validated national schedule. Billing records follow their own statutory retention rules. Do not treat the CRM as the authoritative clinical record unless its role and retention controls are formally approved. |
| **Security Measures** | Platform encryption (Salesforce Shield), RBAC, MFA, logging, DLP. |

## 2. Data Minimization Check
The CRM currently requires the patient's full address for billing. Marketing wants to add a field for "Hobbies and Interests" to personalize campaigns. 
- **DPO Decision:** Rejected. Hobbies are not necessary for medical care and violate the data minimization principle (Art. 5(1)(c)).

