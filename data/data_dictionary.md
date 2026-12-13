# Data Dictionary: Ethiopian SME Cloud Computing Adoption Survey

**Dataset file:** `sme_cloud_adoption_survey_clean.csv`  
**Sample size:** $n = 21$ registered SMEs across Ethiopia  
**Anonymization:** Direct timestamps and personal identifiers were removed; each firm is indexed by `Respondent_ID` (`R01`–`R21`).

---

## 1. Consent & Organizational Profile

| Column | Description | Value Type / Categories |
|---|---|---|
| `Respondent_ID` | Anonymized respondent identifier | `R01`–`R21` |
| `Consent` | Voluntary informed consent confirmation | `Yes, I agree to participate.` |
| `Position` | Role of respondent in the SME | Owner / Founder, General Manager, Deputy CEO, Operations Manager, IT Manager / IT Officer, IT staff member, IT group member, Administrative Staff, Sale man |
| `Sector` | Primary industry sector | Information Technology / ICT, Agriculture, Hospitality / Tourism, Tourism, Retail / Wholesale Trade, Education, Transportation / Logistics, Healthcare, Financial Services, Manufacturing |
| `Location` | Primary region / city administration | Addis Ababa, Amhara, Afar, Central Ethiopia, Dire Dawa, Gambela, Oromia, Sidama, Somali, South Ethiopia |
| `Employees` | Firm headcount bracket | `1–5`, `6–10`, `11–30`, `31–50`, `More than 100` |
| `Operating_Years` | Firm age bracket | `Less than 1 year`, `1–5 years`, `6–10 years`, `11–15 years`, `More than 15 years` |
| `Dedicated_IT` | Availability of dedicated IT personnel | `Yes, a dedicated IT department`, `Yes, one or more IT personnel`, `No, but we outsource IT services`, `No, we manage IT without specialized personnel` |
| `Cloud_Familiarity` | Respondent familiarity with cloud computing | `Not familiar at all`, `Slightly familiar`, `Somewhat familiar`, `Familiar`, `Very familiar` |
| `Cloud_Usage_Status` | Current organizational cloud adoption status | `Yes, extensively`, `Yes, partially`, `No, but we plan to adopt them`, `No, and we have no current plans to adopt them` |
| `Cloud_Services_Used_Or_Considered` | Semicolon-delimited cloud service categories used or considered | Cloud storage, Cloud-based email, Cloud-based accounting/business management systems, Cloud hosting/servers, Cloud-based collaboration tools, Not sure, Not currently using or considering any cloud services |
| `Main_Reason_For_Cloud` | Primary driver for using or considering cloud computing | Improving business efficiency, Accessing data from anywhere, Data backup and recovery, Supporting business growth, Reducing IT costs, Improving collaboration, Not applicable |

---

## 2. Likert-Scale Items (TOE Barriers & Readiness)

All `Q_*` items use a 5-point Likert scale plus an explicit uncertainty option:
- `Strongly Disagree` = `1`
- `Disagree` = `2`
- `Neutral` = `3`
- `Agree` = `4`
- `Strongly Agree` = `5`
- `Not Sure` = treated as non-directional / excluded from numeric mean & correlation calculations (reported separately in item distributions).

### Technological & Infrastructure Barriers (`TECH`)
- `Q_Unreliable_Internet`: Unreliable internet connectivity and limited bandwidth make it difficult to use cloud services.
- `Q_Electricity_Interruptions`: Frequent electricity interruptions affect ability to access cloud services.
- `Q_Lack_Tech_Infrastructure`: Organization lacks adequate technological infrastructure to support cloud adoption.
- `Q_Reliability_Availability_Concerns`: Concerns about reliability and availability of cloud services discourage adoption.

### Security, Privacy & Trust Barriers (`SEC`)
- `Q_Unauthorized_Access_Concern`: Concerned about unauthorized access to sensitive business information stored in the cloud.
- `Q_Data_Breaches_Cyberattacks`: Concerns about data breaches and cyberattacks discourage adoption.
- `Q_Provider_Trust_Uncertainty`: Uncertainty about how cloud providers protect customer information reduces trust.
- `Q_Data_Privacy_Control_Loss`: Concerns about data privacy and losing control over business information discourage adoption.

### Financial & Currency Barriers (`FIN`)
- `Q_High_Subscription_Costs`: Cloud computing subscription and implementation costs are expensive.
- `Q_Foreign_Currency_Difficulty`: Foreign currency exchange difficulties make international cloud services financially challenging.
- `Q_Lack_Finance_Clear_Strategy`: Organization lacks sufficient financial resources and a clear strategy for adopting cloud computing.

### Organizational & Skills Barriers (`ORG`)
- `Q_Lack_Technical_Skills`: Organization lacks employees with sufficient technical skills to manage cloud services.
- `Q_Lack_Awareness_Mgmt_Support`: Limited awareness and insufficient management support discourage cloud adoption.

### Readiness & Adoption Outlook (`READINESS`)
- `Q_Has_Tech_Infrastructure`: Organization has the necessary technological infrastructure and resources to adopt cloud computing.
- `Q_Willing_To_Adopt_If_Addressed`: Organization is willing to adopt or expand cloud services if major challenges are addressed.
- `Q_Has_Skills_Mgmt_Support`: Organization has sufficient technical skills and management support to adopt cloud computing.
- `Q_Benefits_Outweigh_Challenges`: Potential benefits of cloud computing outweigh the challenges associated with adoption.

---

## 3. Open-Ended Synthesis Items

| Column | Description |
|---|---|
| `Biggest_Challenge` | Respondent's single biggest barrier preventing Ethiopian SMEs from adopting cloud computing |
| `Recommended_Actions` | Free-text recommendations to encourage cloud computing adoption among Ethiopian SMEs |


---

## 4. Data Cleaning & Normalization Log

1. **Timestamp & Identifier Removal:** Removed the raw `Timestamp` column and assigned sequential `Respondent_ID` (`R01`–`R21`).
2. **Header Normalization:** Removed embedded line breaks from survey column headers.
3. **Category Standardization:**
   - Standardized `Sector` value `"Tourism"` (`R07`) to `"Hospitality / Tourism"` to match `R12` and `R20`.
   - Standardized `Position` value `"Sale man"` (`R19`) to `"Salesperson"`.
   - Standardized capitalization/spacing in `Main_Reason_For_Cloud` for `R08`.
4. **Multi-Select Consistency:** Removed contradictory `"Not currently using or considering any cloud services"` (`R10`, `R11`, `R17`, `R20`) and redundant `"Not sure"` (`R13`) tags where the respondent simultaneously selected active cloud service categories.
