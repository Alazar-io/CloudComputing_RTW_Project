# Data Analysis and Interpretation of Findings

**Project:** Challenges Affecting the Adoption of Cloud Computing Among Small and Medium Enterprises in Ethiopia  
**Dataset:** `data/sme_cloud_adoption_survey_clean.csv` ($n = 21$, anonymized, timestamp-free)  
**Analysis Script:** `analysis/analyze_survey.py`  

---

## 4. Data Collection Summary

In accordance with the cross-sectional research design, structured questionnaire responses were collected from $n = 21$ decision-makers across Ethiopian SMEs (owners/founders, general managers, deputy CEOs, operations managers, IT managers/staff, and administrative staff). All 21 respondents provided explicit informed consent (`100%`). Timestamps and identifying fields were removed prior to analysis, and respondents were assigned anonymized identifiers (`R01`–`R21`).

---

## 5. Data Analysis

Matching the quantitative and thematic components of the approved research design, the dataset was analyzed using:
1. **Descriptive statistics** (frequencies, percentages, means, standard deviations, and medians) for organizational profiles, cloud usage, and 5-point Likert items (excluding `Not Sure` from numeric means while reporting its count explicitly);
2. **Construct-level group comparisons** (Welch's $t$-tests comparing current adopters vs. non-adopters);
3. **Bivariate Pearson correlations and Ordinary Least Squares (OLS) regression** examining how Technological (`TECH`), Security/Privacy (`SEC`), Financial (`FIN`), and Organizational (`ORG`) barriers—alongside cloud familiarity—relate to cloud readiness and adoption stage; and
4. **Thematic coding** of open-ended recommendations (`Recommended_Actions`) and primary barrier selections (`Biggest_Challenge`).

### 5.1 Sample Profile and Cloud Adoption Status

- **Geographic Distribution:** Slightly over half of the participating firms are based in Addis Ababa ($n = 11$, $52.4\%$), while the remaining $10$ firms ($47.6\%$) span nine regional states and city administrations: Amhara ($2$, $9.5\%$), and $1$ firm ($4.8\%$) each in Afar, Central Ethiopia, Dire Dawa, Gambela, Oromia, Sidama, Somali, and South Ethiopia.
- **Sector Representation:** Information Technology / ICT accounts for $6$ firms ($28.6\%$), followed by Agriculture ($3$, $14.3\%$), Transportation / Logistics ($2$, $9.5\%$), Retail / Wholesale Trade ($2$, $9.5\%$), Hospitality / Tourism ($2$, $9.5\%$), Education ($2$, $9.5\%$), and $1$ firm ($4.8\%$) each in Tourism, Healthcare, Financial Services, and Manufacturing.
- **Firm Size and Age:** Most respondents represent micro and small enterprises with $6\text{–}10$ employees ($6$, $28.6\%$) or $11\text{–}30$ employees ($6$, $28.6\%$), followed by $31\text{–}50$ ($4$, $19.0\%$), $1\text{–}5$ ($3$, $14.3\%$), and more than $100$ employees ($2$, $9.5\%$). Nearly two-thirds have operated for $5$ years or less ($1\text{–}5$ years: $9$, $42.9\%$; less than $1$ year: $5$, $23.8\%$).
- **IT Capacity and Familiarity:** Two-thirds of firms have internal IT capacity—either a dedicated IT department ($7$, $33.3\%$) or one or more IT personnel ($7$, $33.3\%$)—while $4$ ($19.0\%$) manage IT without specialized staff and $3$ ($14.3\%$) outsource IT. Familiarity with cloud computing is concentrated in the middle: *Somewhat familiar* ($8$, $38.1\%$), *Familiar* ($5$, $23.8\%$), *Slightly familiar* ($4$, $19.0\%$), *Very familiar* ($3$, $14.3\%$), and *Not familiar at all* ($1$, $4.8\%$).
- **Current Cloud Adoption Status:** Overall, $15$ firms ($71.4\%$) are current adopters (*Yes, partially*: $11$, $52.4\%$; *Yes, extensively*: $4$, $19.0\%$), whereas $6$ firms ($28.6\%$) are non-adopters (*No, but we plan to adopt them*: $5$, $23.8\%$; *No, and we have no current plans*: $1$, $4.8\%$).
- **Services and Drivers:** The most commonly used or considered services are cloud hosting/servers ($13$ firms, $61.9\%$), cloud storage ($11$, $52.4\%$), cloud-based collaboration tools ($11$, $52.4\%$), cloud accounting/business management systems ($9$, $42.9\%$), and cloud-based email ($6$, $28.6\%$). Primary adoption drivers are improving business efficiency ($7$, $33.3\%$), accessing data from anywhere ($5$, $23.8\%$), and data backup and recovery ($3$, $14.3\%$).

![Current Cloud Adoption Status](../analysis/outputs/adoption_status.svg)

### 5.2 Descriptive Analysis of TOE Barriers and Readiness

Composite construct scores were computed as the mean of valid 1–5 Likert items per respondent (`1 = Strongly Disagree` to `5 = Strongly Agree`).

| Construct | Valid $n$ | Mean | SD | Adopters Mean ($n=15$*) | Non-Adopters Mean ($n=6$) | Welch's $t$ | $p$-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| Organizational & Skills Barriers (`ORG_Barrier`) | 20 | 3.45 | 1.17 | 3.54 | 3.25 | 0.486 | 0.6384 |
| Financial & Currency Barriers (`FIN_Barrier`) | 21 | 3.26 | 1.08 | 3.30 | 3.17 | 0.305 | 0.7644 |
| Technological & Infrastructure Barriers (`TECH_Barrier`) | 21 | 2.93 | 0.92 | 2.75 | 3.38 | -1.420 | 0.1891 |
| Security, Privacy & Trust Barriers (`SEC_Barrier`) | 21 | 2.81 | 0.82 | 2.65 | 3.21 | -1.611 | 0.1334 |
| Overall Barrier Index (`Overall_Barrier`) | 21 | 3.04 | 0.77 | 2.95 | 3.25 | -0.800 | 0.4434 |
| Readiness & Adoption Outlook (`READINESS_Score`) | 21 | 3.32 | 0.69 | 3.20 | 3.62 | -1.665 | 0.1147 |

*\*Note: For `ORG_Barrier`, $n = 14$ among adopters because `R04` selected `Not Sure` on both organizational items.*

At the individual item level, the strongest agreement was observed for:
- **Lack of technical skills** (`Q_Lack_Technical_Skills`): $M = 3.47$, $SD = 1.31$, $57.9\%$ agree/strongly agree ($n = 19$ valid; $2$ `Not Sure`).
- **Lack of financial resources and clear strategy** (`Q_Lack_Finance_Clear_Strategy`): $M = 3.43$, $SD = 1.25$, $47.6\%$ agree/strongly agree ($n = 21$).
- **Limited awareness and insufficient management support** (`Q_Lack_Awareness_Mgmt_Support`): $M = 3.35$, $SD = 1.22$, $47.1\%$ agree/strongly agree ($n = 17$ valid; $4$ `Not Sure`).
- **Inadequate internal technological infrastructure** (`Q_Lack_Tech_Infrastructure`): $M = 3.24$, $SD = 1.18$, $38.1\%$ agree/strongly agree ($n = 21$).
- **Foreign currency exchange difficulties** (`Q_Foreign_Currency_Difficulty`): $M = 3.12$, $SD = 1.02$, $31.2\%$ agree/strongly agree ($n = 16$ valid; $5$ `Not Sure`).
- **High subscription and implementation costs** (`Q_High_Subscription_Costs`): $M = 3.05$, $SD = 1.32$, $45.0\%$ agree/strongly agree ($n = 20$ valid; $1$ `Not Sure`).

Despite these barriers, respondents expressed strong positive outlook and willingness to adopt: $70.0\%$ agreed or strongly agreed that the potential benefits of cloud computing outweigh its challenges ($M = 3.60$, $SD = 0.88$), and $61.9\%$ agreed or strongly agreed that their organization is willing to adopt or expand cloud services if major challenges are addressed ($M = 3.62$, $SD = 0.97$).

![Mean TOE Barrier Scores](../analysis/outputs/toe_barriers_mean.svg)

### 5.3 Correlation and OLS Regression Analysis

Pearson correlations were computed between each TOE barrier construct, cloud familiarity, readiness score, and ordinal adoption stage (`0 = No plans`, `1 = Plan to adopt`, `2 = Partial`, `3 = Extensive`):

| Predictor | $r$ with Readiness | $p$ (Readiness) | $r$ with Adoption Stage | $p$ (Adoption) |
|---|---:|---:|---:|---:|
| `Familiarity_Ordinal` | 0.210 | 0.3605 | **0.677** | **0.0007** |
| `TECH_Barrier` | 0.147 | 0.5252 | **-0.613** | **0.0031** |
| `SEC_Barrier` | 0.175 | 0.4472 | **-0.543** | **0.0110** |
| `Overall_Barrier` | 0.185 | 0.4222 | **-0.487** | **0.0253** |
| `ORG_Barrier` | 0.060 | 0.8016 | -0.175 | 0.4617 |
| `FIN_Barrier` | 0.270 | 0.2364 | -0.130 | 0.5749 |

Two OLS regression models were estimated on complete cases ($n = 20$):
1. **Adoption Stage Model** (`Adoption_Ordinal ~ TECH_Barrier + SEC_Barrier + FIN_Barrier + ORG_Barrier + Familiarity_Ordinal`): The model explained **$65.4\%$** of variance in adoption stage ($R^2 = 0.6538$, Adjusted $R^2 = 0.5301$, $df = 14$). Cloud familiarity showed the largest positive partial association ($\beta = 0.324$, $t = 1.883$, $p = 0.0806$), while technological barriers ($\beta = -0.364$, $p = 0.3085$) and security barriers ($\beta = -0.294$, $p = 0.3841$) carried negative slopes.
2. **Readiness Model** (`READINESS_Score ~ TECH_Barrier + SEC_Barrier + FIN_Barrier + ORG_Barrier`): The four barrier constructs alone explained only $14.0\%$ of variance in readiness ($R^2 = 0.1404$, Adjusted $R^2 = -0.0889$, $df = 15$), with no statistically significant individual predictors ($p > 0.34$).

![Overall Barrier vs Readiness](../analysis/outputs/readiness_vs_barriers.svg)

### 5.4 Thematic Analysis of Open-Ended Responses

When asked to select the **single biggest challenge** preventing Ethiopian SMEs from adopting cloud computing (`Biggest_Challenge`), respondents prioritized:
1. High subscription and implementation costs ($6$, $28.6\%$)
2. Lack of management support and awareness ($4$, $19.0\%$)
3. Lack of technical skills and knowledge ($4$, $19.0\%$)
4. Data security and privacy concerns ($3$, $14.3\%$)
5. Unreliable internet connectivity and electricity ($2$, $9.5\%$)
6. Foreign currency exchange difficulties ($1$, $4.8\%$)
7. Lack of local cloud service provider ($1$, $4.8\%$)

![Biggest Challenge Selected](../analysis/outputs/biggest_challenge.svg)

Coding of free-text recommendations (`Recommended_Actions`) yielded six recurring themes:
1. **Local Cloud Providers & Affordable Pricing** ($10$ respondents, $47.6\%$): Calls for local hosting, birr-denominated pay-as-you-go plans, and easier payment mechanisms (e.g., *"Offer small monthly plans in birr so SMEs avoid big upfront costs"* [`R18`]; *"A local, secure and cheap services should be implemented"* [`R02`]).
2. **Government & Management Support** ($9$ respondents, $42.9\%$): Calls for government incentives for early-stage SMEs, dedicated IT budgets, and leadership commitment (e.g., *"Government must support local SME to adopt Cloud"* [`R19`]; *"managers should provide cloud computing training... and allocate sufficient budgets"* [`R14`]).
3. **Awareness, Training & Experience Sharing** ($8$ respondents, $38.1\%$): Recommendations for staff training, peer case studies, and guided onboarding (e.g., *"Share case studies of Ethiopian SMEs that grew or saved money after moving to the cloud"* [`R16`]; *"Give SMEs a free trial plus a helper who guides them through the first month"* [`R20`]).
4. **Infrastructure Reliability** ($5$ respondents, $23.8\%$): Fixing foundational internet and power stability (*"Fix the basics: internet and power"* [`R09`]).
5. **Security & Data Protection Regulation** ($4$ respondents, $19.0\%$): Clear data protection rules and verifiable security guarantees (*"Provide clear data protection rules"* [`R11`]).
6. **Local-Language Support** ($1$ respondent, $4.8\%$): Documentation and support in Amharic, Afaan Oromo, and Somali [`R15`].
