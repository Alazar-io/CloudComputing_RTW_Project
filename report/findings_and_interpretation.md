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
- **Sector Representation:** Information Technology / ICT accounts for $6$ firms ($28.6\%$), followed by Agriculture ($3$, $14.3\%$), Hospitality / Tourism ($3$, $14.3\%$), Transportation / Logistics ($2$, $9.5\%$), Retail / Wholesale Trade ($2$, $9.5\%$), Education ($2$, $9.5\%$), and $1$ firm ($4.8\%$) each in Healthcare, Financial Services, and Manufacturing.
- **Firm Size and Age:** Most respondents represent micro and small enterprises with $6\text{–}10$ employees ($6$, $28.6\%$) or $11\text{–}30$ employees ($6$, $28.6\%$), followed by $31\text{–}50$ ($4$, $19.0\%$), $1\text{–}5$ ($3$, $14.3\%$), and more than $100$ employees ($2$, $9.5\%$). Nearly two-thirds have operated for $5$ years or less ($1\text{–}5$ years: $9$, $42.9\%$; less than $1$ year: $5$, $23.8\%$).
- **IT Capacity and Familiarity:** Two-thirds of firms have internal IT capacity—either a dedicated IT department ($7$, $33.3\%$) or one or more IT personnel ($7$, $33.3\%$)—while $4$ ($19.0\%$) manage IT without specialized staff and $3$ ($14.3\%$) outsource IT. Familiarity with cloud computing is concentrated in the middle: *Somewhat familiar* ($8$, $38.1\%$), *Familiar* ($5$, $23.8\%$), *Slightly familiar* ($4$, $19.0\%$), *Very familiar* ($3$, $14.3\%$), and *Not familiar at all* ($1$, $4.8\%$).
- **Current Cloud Adoption Status:** Overall, $15$ firms ($71.4\%$) are current adopters (*Yes, partially*: $11$, $52.4\%$; *Yes, extensively*: $4$, $19.0\%$), whereas $6$ firms ($28.6\%$) are non-adopters (*No, but we plan to adopt them*: $5$, $23.8\%$; *No, and we have no current plans*: $1$, $4.8\%$).
- **Services and Drivers:** The most commonly used or considered services are cloud hosting/servers ($13$ firms, $61.9\%$), cloud storage ($11$, $52.4\%$), cloud-based collaboration tools ($11$, $52.4\%$), cloud accounting/business management systems ($9$, $42.9\%$), and cloud-based email ($6$, $28.6\%$). Primary adoption drivers are improving business efficiency ($7$, $33.3\%$), accessing data from anywhere ($5$, $23.8\%$), and data backup and recovery ($3$, $14.3\%$).

![Current Cloud Adoption Status](../analysis/outputs/adoption_status.svg)

### 5.2 Descriptive Analysis of TOE Barriers and Readiness

Composite construct scores were computed as the mean of valid 1–5 Likert items per respondent (`1 = Strongly Disagree` to `5 = Strongly Agree`).

| Construct | Valid $n$ | Cronbach's $\alpha$ | Mean | SD | Adopters Mean ($n=15$*) | Non-Adopters Mean ($n=6$) | Welch's $t$ | $p$-value |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Organizational & Skills Barriers (`ORG_Barrier`) | 20 | 0.542 | 3.45 | 1.17 | 3.54 | 3.25 | 0.486 | 0.6384 |
| Financial & Currency Barriers (`FIN_Barrier`) | 21 | 0.746 | 3.26 | 1.08 | 3.30 | 3.17 | 0.305 | 0.7644 |
| Technological & Infrastructure Barriers (`TECH_Barrier`) | 21 | 0.787 | 2.93 | 0.92 | 2.75 | 3.38 | -1.420 | 0.1891 |
| Security, Privacy & Trust Barriers (`SEC_Barrier`) | 21 | 0.830 | 2.81 | 0.82 | 2.65 | 3.21 | -1.611 | 0.1334 |
| Overall Barrier Index (`Overall_Barrier`) | 21 | — | 3.04 | 0.77 | 2.95 | 3.25 | -0.800 | 0.4434 |
| Readiness & Adoption Outlook (`READINESS_Score`) | 21 | 0.660 | 3.32 | 0.69 | 3.20 | 3.62 | -1.665 | 0.1147 |

*\*Note: For `ORG_Barrier`, $n = 14$ among adopters because `R04` selected `Not Sure` on both organizational items. Cronbach's $\alpha$ was computed on complete cases per construct ($n = 16\text{–}21$); `TECH_Barrier`, `SEC_Barrier`, and `FIN_Barrier` all exceeded the $0.70$ reliability threshold.*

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

#### Subgroup Comparisons by Sector and IT Capacity

| Subgroup | $n$ | Adoption Rate (%) | Overall Barrier Mean | Readiness Mean |
|---|---:|---:|---:|---:|
| ICT Sector | 6 | 100.0% | 3.26 | 3.71 |
| Non-ICT Sectors | 15 | 60.0% | 2.95 | 3.17 |
| In-house IT Staff / Dept | 14 | 85.7% | 2.87 | 3.34 |
| Outsourced / No Specialized IT | 7 | 42.9% | 3.37 | 3.29 |

Adoption is universal among ICT firms ($100.0\%$) compared with $60.0\%$ in non-ICT sectors, and firms with in-house IT capacity adopt at twice the rate ($85.7\%$) of firms without specialized internal IT staff ($42.9\%$), while also perceiving lower overall barriers ($M = 2.87$ vs. $3.37$).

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

---

## 6. Interpretation of Findings

### 6.1 Major Findings

1. **Partial Adoption Outpaces Deep Integration:** While $71.4\%$ ($15/21$) of surveyed SMEs report using cloud services, most are *partial* adopters ($52.4\%$) rather than *extensive* adopters ($19.0\%$), and $23.8\%$ are still in the planning stage. Cloud adoption among Ethiopian SMEs is therefore characterized by selective entry-level or hybrid use (hosting, storage, collaboration) rather than full-scale cloud transformation.
2. **Skills, Financial Strategy, and Management Support Rank Highest Overall—Yet Infrastructure & Security Separate Adopters from Non-Adopters:** Across the full sample, organizational/skills barriers (`ORG_Barrier`, $M = 3.45$) and financial/strategy barriers (`FIN_Barrier`, $M = 3.26$) recorded the highest mean agreement, and high subscription/implementation cost was the most frequently cited *single biggest challenge* ($28.6\%$), followed by lack of management support/awareness ($19.0\%$) and lack of technical skills ($19.0\%$). However, bivariate correlations reveal an important distinction: **technological/infrastructure barriers** ($r = -0.613, p = 0.0031$) and **security/privacy barriers** ($r = -0.543, p = 0.0110$)—along with **cloud familiarity** ($r = 0.677, p = 0.0007$)—showed the strongest, statistically significant associations with actual adoption stage.
3. **High Willingness Coexists with Structural Bottlenecks:** Even among non-adopters, respondents reported high willingness to adopt if barriers are addressed and strong agreement that cloud benefits outweigh challenges ($70.0\%$ overall). Consequently, `READINESS_Score` was slightly higher among non-adopters ($M = 3.62$) than adopters ($M = 3.20$, $p = 0.1147$), indicating that non-adoption in this sample is driven less by skepticism of cloud value than by unresolved operational, financial, and capability constraints.
4. **Uncertainty Around Foreign-Currency and Management Items:** Five respondents ($23.8\%$) selected `Not Sure` on foreign-currency exchange difficulties and four ($19.0\%$) selected `Not Sure` on management support/awareness, reflecting either delegated IT decision-making where technical staff lack visibility into FX billing or early-stage organizational awareness gaps.

### 6.2 Relationship to Research Questions

- **RQ1 (*What technological, organisational and environmental factors hinder cloud computing adoption among small and medium enterprises in Ethiopia?*):**  
  The data confirm that barriers span all three TOE dimensions:
  - *Technological:* Inadequate internal infrastructure ($M = 3.24$), cloud reliability/availability concerns ($M = 2.95$), and unreliable internet connectivity ($M = 2.90$, $38.1\%$ agreement), which together correlate strongly and negatively with adoption depth ($r = -0.613$).
  - *Organisational:* Shortage of technical cloud skills ($M = 3.47$, highest single-item mean; $57.9\%$ agreement), limited awareness and management support ($M = 3.35$), and lack of financial resources/clear adoption strategy ($M = 3.43$).
  - *Environmental:* High subscription/implementation costs ($M = 3.05$, top single biggest challenge at $28.6\%$), foreign-currency exchange difficulties ($M = 3.12$), security/data privacy concerns ($M = 2.81$, $r = -0.543$ with adoption), and absence of affordable local cloud providers.

- **RQ2 (*How do the identified technological, organisational and environmental challenges influence Ethiopian SMEs’ decisions and readiness to adopt cloud computing services?*):**  
  In bivariate Pearson correlations, higher technological/infrastructure barrier scores (r = -0.613, p = 0.0031) and security/privacy barrier scores (r = -0.543, p = 0.0110) were associated with lower adoption stage; cloud familiarity was associated with higher adoption stage (r = 0.677, p = 0.0007). These are unadjusted associations. In the separate five-predictor OLS model using complete cases (n = 20), R² = 0.6538 (adjusted R² = 0.5301), but none of the five individual predictors had p < 0.05 (the lowest was familiarity, p = 0.0806). Thus, the bivariate correlations should not be described as independent effects in the adjusted model. Because adoption stage is ordinal and the sample is small, interpret the OLS findings as exploratory and do not infer causation. The readiness model also showed limited fit (R² = 0.1404; adjusted R² = -0.0889), with no individual predictor meeting p < 0.05. The reported willingness and perceived benefits are descriptive evidence of stated openness to adoption if barriers are addressed.

### 6.3 Practical Implications

- **For SME Owners and Managers:** Closing the familiarity and skills gap is the fastest internal lever. Managers should pair cloud adoption with targeted staff training, clear adoption roadmaps, and low-risk pilot projects (e.g., cloud backup, email, and accounting) rather than attempting all-at-once migration.
- **For Local Cloud Providers and Telecoms:** Nearly half of respondents ($47.6\%$) called for local cloud providers and birr-denominated, pay-as-you-go monthly pricing to eliminate foreign-currency friction and high upfront costs. Providers can accelerate SME onboarding by bundling free trials with first-month guided technical support (`R20`) and offering documentation/support in local languages such as Amharic, Afaan Oromo, and Somali (`R15`).
- **For Policymakers and Digital Ethiopia 2030 Stakeholders:** Continued investment in broadband and power stability remains foundational (`R09`), alongside clear national data-protection regulations (`R11`) and targeted incentives or experience-sharing programs for early-stage SMEs (`R03`, `R08`, `R16`).

### 6.4 Limitations

1. **Sample Size and Statistical Power:** The achieved survey sample ($n = 21$) is substantially smaller than the proposal's initial target of $100\text{–}150$ SMEs. With $n = 20$ complete cases in the 5-predictor OLS model, individual regression coefficients lack statistical power even when overall $R^2$ is large, and Welch's $t$-tests between adopters ($n = 15$) and non-adopters ($n = 6$) are underpowered.
2. **Sectoral and Geographic Skew:** Over half of respondents are located in Addis Ababa ($52.4\%$) and $28.6\%$ operate in ICT, which likely overstates baseline cloud familiarity and partial adoption relative to non-ICT SMEs in rural or underserved regions.
3. **Absence of Semi-Structured Interviews and Organizational Documents:** While the proposal specified $8\text{–}12$ purposive semi-structured interviews and organizational/policy document triangulation, the current dataset comprises structured survey responses (including open-ended text) only. Future work should incorporate interview transcripts to deepen causal-mechanism explanations.
4. **Cross-Sectional Design and Self-Report Bias:** Because data were collected at a single point in time via self-report, all relationships represent statistical associations rather than causal effects, and `Not Sure` responses on financial/management items reduced valid item counts slightly ($n = 16\text{–}20$).
