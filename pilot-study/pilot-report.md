# Pilot Study & Preliminary Instrument Review Report

**Study Title:** Challenges Affecting the Adoption of Cloud Computing Among Small and Medium Enterprises in Ethiopia  
**Course:** Research and Technical Writing  
**Institution:** Addis Ababa University — College of Natural and Computational Sciences, Department of Information Science  
**Instrument Reviewed:** [`instruments/survey_questionnaire.md`](../instruments/survey_questionnaire.md)

---

## 1. Purpose of the Pilot Review
Prior to distributing the main survey, the research group conducted a small preliminary review (informal pre-test) of the draft structured questionnaire. The objective was to evaluate item clarity, readability, and local relevance for Ethiopian SME respondents, and to identify any technical terms or phrasing that were difficult to understand.

---

## 2. Pilot Participants and Separation from Main Sample
- **Pilot Sample Size:** Five ($5$) SME employees participated in reviewing the draft questionnaire.
- **Separation from Analytical Data:** The five ($5$) pilot reviewers were kept strictly separate from the twenty-one ($21$) SME decision-makers who later completed the main survey. No pilot responses are included in [`data/sme_cloud_adoption_survey_clean.csv`](../data/sme_cloud_adoption_survey_clean.csv).

---

## 3. Procedure
- **Timing:** Conducted prior to main survey distribution.
- **Scope:** Reviewers read through the draft questionnaire sections (Consent, Organizational Profile & Cloud Usage, TOE Barriers & Readiness Likert items, and Open-Ended Perspectives) and flagged items or terms that were unclear or difficult to interpret.
- **Note on Scope:** The pre-test was conducted as a qualitative clarity review; formal completion-time logging and statistical reliability testing (Cronbach's $\alpha$) were not computed on the 5-person pilot sample. Internal consistency was subsequently evaluated on the main survey dataset ($n = 21$) in [`analysis/analyze_survey.py`](../analysis/analyze_survey.py), where `TECH_Barrier` ($\alpha = 0.787$), `SEC_Barrier` ($\alpha = 0.830$), and `FIN_Barrier` ($\alpha = 0.746$) all exceeded $0.70$.

---

## 4. Feedback Identified and Instrument Revisions Made
Reviewers identified several draft questions whose wording was overly technical or difficult to understand quickly. Based on this feedback, the research group made the following revisions before launching main data collection:
1. **Simplified Question Wording:** Rewrote complex or technical phrasing across the Technology–Organization–Environment (TOE) barrier items into direct, plain-language statements so non-IT SME managers could interpret them easily.
2. **Improved Response Clarity & Pacing:** Adjusted item structure and retained an explicit `Not Sure` option alongside the 5-point Likert scale (`Strongly Disagree` to `Strongly Agree`) so respondents could answer accurately and more quickly without guessing on unfamiliar items (such as foreign-currency billing or management support).

---

## 5. Ethical Considerations & Readiness Outcome
- Participation in the preliminary review was strictly voluntary, and no personal identifiers, company names, or sensitive business records were retained from the five reviewers.
- Following the wording simplifications and clarity adjustments, the finalized questionnaire ([`instruments/survey_questionnaire.md`](../instruments/survey_questionnaire.md)) was approved by the group for main data collection, yielding $n = 21$ completed survey responses.
- **Note:** Qualitative interviews were not carried out in the current phase; only the structured survey questionnaire was piloted and administered.
