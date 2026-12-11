# Fact-check, Group B (clinical): 2026-12-11

Protocol: claim-gate Level 3 (source fetched in this session, quote recorded). Result: 9 FINE, 3 SOFT, 0 WRONG.

Access notes:
- NICE NG87 returned 403 to WebFetch (recommendations page, PDF and CKS). B11 therefore rests on an NHS ICB shared care guideline that says its monitoring follows NG87.
- The Harvard ASRS page returned 503, so the Kessler 2005 abstract and the official ASRS v1.1 PDFs were used instead.

| # | Verdict | Source | Supporting quote | Notes / replacement |
|---|---|---|---|---|
| B1 | FINE | Kessler et al. 2005, Psychological Medicine, https://doi.org/10.1017/s0033291704002892 | "The ASRS includes 18 questions about frequency of recent DSM-IV Criterion A symptoms of adult ADHD." | |
| B2 | FINE | ASRS v1.1 Symptom Checklist Instructions, https://depts.washington.edu/psychres/wordpress/wp-content/uploads/2017/09/asrs_inst.pdf | "The checklist takes about 5 minutes to complete" | |
| B3 | FINE | ASRS v1.1 Screener (NYU/Harvard 2023), https://nyulangone.org/files/adhd-screener.pdf | "An accurate diagnosis can only be made through a clinical evaluation." | |
| B4 | SOFT → rewritten | Young et al. 2020, BMC Psychiatry, https://doi.org/10.1186/s12888-020-02707-9 | "Norms from predominantly male or mixed-sex samples may disadvantage female patients." / "Rigid adherence to cut-offs may lead to a high proportion of false positives and negatives." | No source says masking lowers self-report scores. New line: "scored low? screens can miss women. if it fits, go anyway." |
| B5 | FINE | Young et al. 2020 | "If available, reports from childhood (for example, school, social service and/or previous clinical reports) are likely to be informative." | Woman-note material: "it may not be possible to rely on school reports when assessing females, as subtle hyperactive-impulsive symptoms may have been missed by teachers" |
| B6 | FINE | Young et al. 2020 | "Females with ADHD may be overlooked and/or their symptoms misinterpreted, particularly for those ... who have developed strategies to mask or compensate for their difficulties." | |
| B7 | FINE | Young et al. 2020; NHS ADHD in adults, https://www.nhs.uk/conditions/adhd-adults/ | "It is not uncommon that adults with ADHD are treated for anxiety and/or depression in the first instance." / "Low mood, emotional lability, or anxiety may be especially common in females with ADHD." | |
| B8 | FINE | Young et al. 2020; NHS ADHD in adults | "The assessment process is typically tripartite involving the use of rating scales, a clinical interview and ideally objective information from informants or school reports." / NHS: "The specialist may want to contact someone who knows you well" | A childhood informant is the ideal; a current partner or friend is the fallback. |
| B9 | FINE | CNWL, https://cnwl.nhs.uk/services/mental-health-services/cnwl-adult-adhd-service/adhd-assessment-and-treatment; Oxford Health, https://oxfordhealth.nhs.uk/oxon-adult-adhd/referrals/assessment/ | CNWL: "This is usually a virtual assessment" / "This usually take 1.5 – 2hours." Oxford: "between 90 minutes and 3 hours." | Re-checked word for word against the live pages on 2026-12-11 (curl + text extraction). CNWL also says: "You may need a second appointment to complete the assessment." |
| B10 | SOFT → rewritten | Antshel et al. 2009, Psychological Medicine, https://doi.org/10.1017/S0033291708004959 | "adults with ADHD and a high IQ display patterns of functional impairments ... that parallel those found in the average-IQ adult ADHD population." | The evidence is about IQ, not grades. New line: "a high iq doesn't rule it out." |
| B11 | FINE | NHS NEL ICB shared care guideline 07/2023, https://primarycare.northeastlondon.icb.nhs.uk/wp-content/uploads/2023/08/Methylphenidate-lisdexamfetamine-dexamfetamine-and-atomoxetine-adult-ADHD-SCG_07.2023.pdf | "Titrate against symptoms and side effects at weekly intervals." / "Blood pressure and pulse should be recorded ... at each adjustment of dose" / "Monitor changes in sleep pattern" / "Weight — Baseline, months 3 & 6" | Says it follows NG87, which could not be fetched directly. |
| B12 | SOFT → rewritten | de Jong et al. 2023, Frontiers in Psychiatry, https://doi.org/10.3389/fpsyt.2023.1306194 | "we noted several women describing exacerbation of their ADHD and depressive symptoms in the premenstrual week and/or insufficient effect of their established dosage of psychostimulant." | "Many" is unsupported: the case series has n=9. New line: "some women say meds feel weaker the week before a period." |

## Papers referenced
- DOI:10.1017/s0033291704002892 | The WHO Adult ADHD Self-Report Scale (ASRS) | Kessler RC et al. | 2005 | Psychological Medicine | https://doi.org/10.1017/s0033291704002892
- URL:https://depts.washington.edu/psychres/wordpress/wp-content/uploads/2017/09/asrs_inst.pdf | ASRS-v1.1 Symptom Checklist Instructions | WHO Workgroup on Adult ADHD | n.d. | instrument | same
- URL:https://nyulangone.org/files/adhd-screener.pdf | ASRS-v1.1 Screener | NYU / Harvard | 2023 | instrument | same
- DOI:10.1186/s12888-020-02707-9 | Females with ADHD: expert consensus statement | Young S et al. | 2020 | BMC Psychiatry | https://doi.org/10.1186/s12888-020-02707-9
- URL:https://www.nhs.uk/conditions/adhd-adults/ | ADHD in adults | NHS | accessed 2026 | nhs.uk | same
- URL:https://cnwl.nhs.uk/services/mental-health-services/cnwl-adult-adhd-service/adhd-assessment-and-treatment | ADHD assessment and treatment | CNWL NHS FT | accessed 2026 | web | same
- URL:https://oxfordhealth.nhs.uk/oxon-adult-adhd/referrals/assessment/ | Oxfordshire Adult ADHD: Assessment | Oxford Health NHS FT | accessed 2026 | web | same
- URL:https://primarycare.northeastlondon.icb.nhs.uk/wp-content/uploads/2023/08/Methylphenidate-lisdexamfetamine-dexamfetamine-and-atomoxetine-adult-ADHD-SCG_07.2023.pdf | NEL Shared Care Guideline, adult ADHD | NHS NEL ICB | 2023 | guideline | same
- DOI:10.1017/s0033291708004959 | Is adult ADHD a valid diagnosis in the presence of high IQ? | Antshel KM et al. | 2009 | Psychological Medicine | https://doi.org/10.1017/S0033291708004959
- DOI:10.3389/fpsyt.2023.1306194 | Female-specific pharmacotherapy in ADHD: premenstrual adjustment of psychostimulant dosage | de Jong M et al. | 2023 | Frontiers in Psychiatry | https://doi.org/10.3389/fpsyt.2023.1306194
- DOI:10.1016/j.psyneuen.2017.11.015 | Reproductive steroids and ADHD symptoms across the menstrual cycle | Roberts B et al. | 2018 | Psychoneuroendocrinology | https://doi.org/10.1016/j.psyneuen.2017.11.015
- DOI:10.1177/10870547261427555 | "Controlled by Female Hormones" | McTaggart J et al. | 2026 | J Atten Disord | https://doi.org/10.1177/10870547261427555
- DOI:10.1016/j.pnpbp.2025.111261 | The effects of psychostimulants in menstruating women with ADHD | Findeis H, Strauß M | 2025 | Prog Neuropsychopharmacol Biol Psychiatry | https://doi.org/10.1016/j.pnpbp.2025.111261
