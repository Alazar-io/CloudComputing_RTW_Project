# Group Meeting Notes and Research Progress Log

**Study Title:** Challenges Affecting the Adoption of Cloud Computing Among Small and Medium Enterprises in Ethiopia  
**Course:** Research and Technical Writing — Department of Information Science, Addis Ababa University  
**Last Updated:** December 13, 2026

**Group Members:**
- Abdulmalik Muhidin (`UGR/2859/17`)
- Alazar Wondifraw (`UGR/2894/17`)
- Abdunasir Hassen (`UGR/4133/17`)
- Amin Ahmed (`UGR/6904/17`)
- Aymen Muhammed (`UGR/7906/17`)

---

## Summary of Group Discussions

### Meeting 1: Choosing the Topic and Narrowing Our Focus
*October 2026 — Topic Selection*

We started by talking about everyday businesses we see around us—shops, small offices, clinics, and service firms—that still keep their records on a single office computer, local spreadsheets, or paper ledgers. Even though cloud tools are widely promoted for flexibility and cost savings, smaller Ethiopian firms rarely seem to use them beyond basic storage or email.

- **Main takeaway:** Rather than looking at cloud computing purely as a technical topic, we wanted to understand what actually holds Ethiopian SMEs back on the ground.
- **Agreed:** Focus specifically on registered small and medium enterprises in Ethiopia and frame the study around practical adoption barriers rather than technical architecture alone.

---

### Meeting 2: Reviewing Earlier Studies and Setting Objectives
*Late October 2026 — Proposal Preparation (Submitted October 28, 2026)*

Each member brought notes from earlier Ethiopian studies, graduate theses, and developing-economy papers (including Seifu et al., 2017; Melese, 2017; Woldegebreal, 2018; Senyo et al., 2018; and Ali et al., 2023). Looking across those readings, the same four constraint areas kept coming up: unstable internet and power, concerns about data security and provider trust, subscription and foreign-currency costs, and a shortage of in-house technical skills and management backing.

- **Agreed:** Organize the study using the Technology–Organization–Environment (TOE) framework and center our research questions on (1) which technological, organizational, and environmental factors hinder adoption, and (2) how those barriers relate to SMEs' readiness and adoption decisions (`proposal/proposal.md`).

---

### Meeting 3: Designing the Questionnaire, Ethics, and Pilot Review
*Late November – Early December 2026 — Instrument & Pilot Phase*

We knew busy SME owners and managers would not complete a long academic survey, so we aimed for a questionnaire someone could finish comfortably in about 7–10 minutes (`instruments/survey_questionnaire.md`). To protect respondents' privacy and encourage honest answers, we agreed upfront not to collect personal names, phone numbers, emails, or company names, and to place an informed consent check at the very start (`instruments/informed_consent.md`).

We chose 5-point agreement scales (`Strongly Disagree` to `Strongly Agree`) for the barrier and readiness items, kept an explicit `Not Sure` option so respondents would not guess on unfamiliar issues like foreign-currency billing, and added two open-ended items for each respondent's single biggest challenge and practical recommendations.

Before circulating the survey widely, five SME employees reviewed the draft questionnaire in an informal pre-test (`pilot-study/pilot-report.md`). They pointed out several items that felt too technical at first glance, so we rewrote those statements in plain, direct language for non-IT managers before finalizing the form. (Those five pilot reviewers were kept completely separate from the main survey sample.)

---

### Meeting 4: Survey Outreach and Sample Scope
*Early December 2026 — Data Collection*

During distribution, we tried not to limit outreach only to ICT startups in Addis Ababa. Members shared the anonymous form through contacts across other sectors—agriculture, hospitality and tourism, trade, education, healthcare, transport, manufacturing, and financial services—and across multiple regions.

Given the semester timeline, reaching our original proposal target of 100–150 SMEs plus 8–12 follow-up interviews proved difficult. We agreed to prioritize clean, verified survey responses from actual SME decision-makers (owners, founders, general managers, deputy CEOs, operations managers, IT staff, and administrative staff) and document the smaller sample size and deferred interviews openly in the study's limitations.

---

### Meeting 5: Checking and Cleaning the Survey Data
*December 11–12, 2026 — Data Quality Review*

When we first pulled the exported spreadsheet for an interim check (`R04`–`R21`), we caught several issues that needed cleanup before running any statistics:
- **Duplicate submissions:** Eight respondent IDs (`R07`, `R08`, `R10`, `R11`, `R13`, `R17`, `R19`, `R20`) had appeared twice across 26 raw rows, which had to be deduplicated back down to 18 unique firms.
- **Pending entries & repeated item:** Responses `R01`–`R03` still needed to be folded into the sheet, and we noticed that the willingness question had been included twice in the raw form export with different answer choices, so it needed to be consolidated cleanly.
- **Inconsistent labels:** A few categories differed slightly in wording (for example, `"Tourism"` vs. `"Hospitality / Tourism"` and `"Sale man"` vs. `"Salesperson"`), and five respondents (`R10`, `R11`, `R13`, `R17`, `R20`) had selected `"Not currently using or considering any cloud services"` or `"Not sure"` alongside active cloud services.

**Agreed:** Count each organization once, merge `R01`–`R21` into a single anonymized dataset (`data/sme_cloud_adoption_survey_clean.csv`), strip timestamps, standardize inconsistent labels (logged in `data/data_dictionary.md`), and exclude `Not Sure` from numeric Likert means and correlations rather than silently recoding it as `Neutral` (`3`).

---

### Meeting 6: Reviewing Results and Finalizing Submission Deliverables
*December 12–13, 2026 — Analysis, Reporting & Submission Wrap-Up*

We ran our Python analysis pipeline (`analysis/analyze_survey.py`) and reviewed the findings (`report/findings_and_interpretation.md`). A few points stood out in our discussion:
- Even though **71.4%** (`15/21`) of surveyed SMEs use some cloud tools, most (`52.4%`) are only partial adopters rather than extensive users (`19.0%`).
- Across the whole sample, organizational/skills barriers (`M = 3.45`) and financial/currency barriers (`M = 3.26`) had the highest average agreement, and high subscription/implementation costs topped the single-biggest-challenge list.
- At the same time, **technological/infrastructure barriers** (`r = -0.613`), **security/privacy barriers** (`r = -0.543`), and **cloud familiarity** (`r = 0.677`) showed the strongest associations with how far a firm had actually progressed in adoption.
- Non-adopters still reported strong positive willingness to adopt if key bottlenecks are addressed—meaning hesitation is driven more by practical constraints than disbelief in cloud benefits.
- In written recommendations, respondents repeatedly called for affordable local birr-priced cloud providers, training and peer case studies, reliable internet and power, and clear data-protection rules.

**Final wrap-up items agreed for the December 13 submission:**
1. Finalize the shared reference list (`references/references.md`) and group meeting log (`meeting-notes/meeting_notes.md`).
2. Reconcile the manual recommendation coding and data-quality notes from `amin-analysis-interpretation` with `main`.
3. Assemble the complete final report (integrating Sections 1–3, Sections 4–6, conclusion, and references) and prepare the presentation slides in `presentation/`.

---

## Research Workflow Summary

Our study follows a cross-sectional survey workflow grounded in the TOE framework (the full proposal originally planned complementary semi-structured interviews, which were deferred in this phase due to time and access constraints):

1. **Define the problem and TOE variables:** Frame RQ1 and RQ2 around technological, organizational, security/privacy, and financial/currency barriers plus readiness.
2. **Review prior literature and policy:** Consult Ethiopian theses, developing-economy SME studies, and *Digital Ethiopia 2025/2030* alongside Proclamation No. 1321/2024.
3. **Design and pre-test the questionnaire:** Build a brief consent-first online survey and refine wording after an informal 5-person SME pilot review.
4. **Collect survey responses:** Distribute the anonymous form via purposive and network outreach to SME owners, managers, and IT decision-makers across sectors and regions.
5. **Clean and document the dataset:** Remove timestamps and duplicate rows, normalize labels, retain `Not Sure` separately, and verify completeness (`R01`–`R21`).
6. **Analyze quantitatively and thematically:** Compute descriptive statistics, construct reliability (Cronbach's $\alpha$), Welch's $t$-tests, Pearson correlations, OLS regressions, subgroup comparisons, and thematic groupings of written recommendations (`analysis/analyze_survey.py`).
7. **Interpret and report:** Compare results against prior Ethiopian and East African studies, state limitations candidly as associational evidence, and outline practical recommendations.

---

## Current Data Snapshot (Cleaned Dataset)

After deduplicating the interim export (`18` unique records across `R04`–`R21`, where `8` were in Addis Ababa) and merging `R01`–`R03`, the finalized dataset in `data/sme_cloud_adoption_survey_clean.csv` contains **$n = 21$ unique Ethiopian SMEs** (`R01`–`R21`) with zero missing cells:

- **Adoption status:** `15` current adopters (`71.4%`: `11` partial, `4` extensive) and `6` non-adopters (`28.6%`: `5` planning to adopt, `1` with no current plans).
- **Geography & sector spread:** `11` firms (`52.4%`) are in Addis Ababa and `10` (`47.6%`) are across nine regional states/city administrations (Amhara, Afar, Central Ethiopia, Dire Dawa, Gambela, Oromia, Sidama, Somali, and South Ethiopia); `6` (`28.6%`) are in ICT and `15` (`71.4%`) are in non-ICT sectors.

| Single Biggest Challenge Chosen | Respondents (of 21) | Share |
| --- | ---: | ---: |
| High subscription and implementation costs | 6 | 28.6% |
| Lack of management support and awareness | 4 | 19.0% |
| Lack of technical skills and knowledge | 4 | 19.0% |
| Data security and privacy concerns | 3 | 14.3% |
| Unreliable internet connectivity and electricity | 2 | 9.5% |
| Foreign currency exchange difficulties | 1 | 4.8% |
| Lack of local cloud service provider | 1 | 4.8% |

Because the achieved sample is small ($n = 21$) and tilted toward Addis Ababa (`52.4%`) and ICT firms (`28.6%`), these figures are treated as exploratory patterns rather than generalized estimates for all SMEs in Ethiopia.
