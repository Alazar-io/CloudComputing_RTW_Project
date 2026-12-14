# Data Quality and Recommendation Review

## Scope

This review uses the anonymized, cleaned survey file data/sme_cloud_adoption_survey_clean.csv and the existing script in analysis/analyze_survey.py. It documents checks on the cleaned file available at the time of review; it does not claim comparison against original questionnaire submissions or independent verification of data collection. The open-ended material reviewed here is the survey's Recommended_Actions field, so the themes reported below are survey recommendation themes, not interview findings. Interview data collection and organization are still in progress; interview findings should be incorporated only if transcripts are completed and included in the final analysis.

## Data preparation and quality checks

- The file contains 21 respondent records and 31 columns, including the respondent ID and consent field.
- IDs run from R01 to R21, with no duplicate IDs observed.
- All 21 records show the same affirmative consent response.
- A row-by-row review found no blank cells in the cleaned file. No records were removed or values changed during this review.
- The Likert answers use the five expected agreement labels; the additional response Not Sure is retained as its own category rather than treated as a midpoint.
- Cloud-usage answers distinguish current partial/extensive use from plans to adopt and from having no current plan. For interpretation, planning to adopt should not be described as current adoption.
- The script maps agreement responses to 1–5 and leaves Not Sure outside that numeric mapping. Consequently, item/construct summaries can use fewer than 21 responses where Not Sure occurs; denominators should be reported and the answer should not be silently recoded as neutral.

These checks establish consistency within the cleaned file only. They cannot confirm that the cleaned values exactly match the original submitted questionnaires.

## Manual coding of written recommendations

Each recommendation was reviewed for its meaning and assigned one or more themes. Multiple coding is allowed because a single response may suggest more than one action. Percentages use all 21 respondents as the denominator, and theme totals therefore do not sum to 100%.

| Theme | What was grouped under it | Respondents | Count | Percent |
|---|---|---|---:|---:|
| Awareness, training, and learning | Awareness raising, staff training, skills development, experience sharing, case studies, or guided trials | R01, R03, R05, R06, R07, R13, R14, R16, R20 | 9 | 42.9% |
| Affordable access and local service options | Lower-cost or flexible payment, local providers, incentives/pilots, or supported trials that reduce adoption barriers | R02, R04, R06, R10, R12, R18, R20, R21 | 8 | 38.1% |
| Government, management, and provider support | Action explicitly requested from government, managers, or service providers | R06, R07, R08, R14, R19 | 5 | 23.8% |
| Infrastructure reliability | Improving internet, electricity, or underlying technology infrastructure | R05, R06, R07, R09 | 4 | 19.0% |
| Security and data protection | More secure services, clearer data-protection rules, trusted safeguards, or backup assurances | R01, R02, R11, R17 | 4 | 19.0% |
| Local-language support | Cloud services, materials, or customer support in local languages | R15 | 1 | 4.8% |

The most frequent coded recommendation was building awareness, skills, and practical understanding. Affordable access and local service options were also common. These themes describe what respondents recommended; they do not show that any intervention has been implemented or would cause adoption.

## Review of analysis consistency and limits

- The dataset has 21 records, consistent with the sample size reported by the existing analysis outputs.
- The existing script already supplies the descriptive statistics, charts, construct summaries, correlations, and regression output. This review does not reproduce those tables or charts.
- The script's recommendation-theme function is based on keyword matches. That is useful for an initial scan but may assign a response based on a broad word without checking its meaning. The manual coding above is a content-based review and should be used when discussing recommendation themes; do not present the keyword counts as if they were independently verified thematic coding.
- Adoption stage is ordered, and the analytic sample is small. Correlations and the multivariable OLS model should be presented as exploratory associations, not causal effects or proof that a particular factor determines adoption. The existing interpretation should continue to distinguish bivariate correlations from the adjusted regression results.

## Suggested report use

Use the quality-check summary to describe the cleaned dataset and the manual coding table to summarize survey recommendations. Keep the existing quantitative outputs as the source for descriptive and statistical results. Describe the findings as based on the survey data analyzed here; update the analysis if interview transcripts or other planned evidence are completed and incorporated. Do not claim validation against original submissions unless such a comparison is actually performed.
