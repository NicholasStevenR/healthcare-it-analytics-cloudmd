# Project 2: Employee Assistance Program Mental Health Session Analytics

**Employer:** CloudMD | **Role:** Data Analyst, Virtual Care Platform Analytics
**Methods:** XmR Control Chart (EAP Session Utilization Rate) + p-Chart (Mental Health Session Completion Rate)
**Tools:** Python (numpy, matplotlib), SPC, CAMH Benchmark Standards, Stepped Care Model

---

## Business Context

CloudMD's Employee Assistance Programme (EAP) delivers mental health, work stress, substance use, and relationship counselling services to employer group plan members across Canada. Session utilization rate and mental health session completion rate are primary EAP quality KPIs aligned to CAMH benchmark utilization standards and the Stepped Care Model for mental health delivery. This project applied SPC to 24 months of EAP platform data spanning anxiety/depression (44%), work stress (28.4%), substance use (14.4%), and relationship counselling (13.2%) to identify assignable-cause variation in utilization and engagement.

---

## XmR Analysis: EAP Session Utilization Rate (X-bar = 14.2%)

The Individual (X) chart tracked the monthly proportion of eligible employees using EAP services. Control limits: X-bar ± 3σ (σ = MR-bar / 1.128).

**Out-of-Control Events:**

1. **Month 4 — COVID-19 Mental Health Surge (above UCL, 22.8%):** COVID lockdowns, employment uncertainty, and social isolation drove an 8.6pp above-UCL surge in EAP utilization. Anxiety and depression claims rose 68% within 60 days. Platform capacity expanded through rapid onboarding of 42 additional contracted mental health practitioners.

2. **Month 13 — Hybrid Work Policy Launch — Second Utilization Wave (above UCL, 21.4%):** Major employer plan sponsors' transition to hybrid work models triggered a second utilization wave as employees sought support for work-life boundary management and remote work burnout. Utilization rose 7.2pp above X-bar — a distinct second peak from the initial COVID surge, confirmed through cohort segmentation analysis.

3. **Month 20 — Post-Acute Normalization (below LCL, 9.4%):** As COVID restrictions fully lifted and workplace normalisation progressed, EAP utilization fell 4.8pp below LCL. Analysis confirmed this as a structural demand reduction — not a platform access issue — with anxiety/depression claims declining 34% while substance use claims remained elevated 12% above baseline.

---

## p-Chart Analysis: Mental Health Session Completion Rate (p-bar = 72.4%, n = 500/month)

The p-chart tracked the proportion of scheduled mental health EAP sessions fully completed (vs. no-show, cancellation, or technical failure). UCL/LCL: p-bar ± 3√(p-bar(1−p-bar)/n).

**Out-of-Control Events:**

1. **Month 6 — Videoconference Reliability Issues (below LCL, 63.8%):** A platform infrastructure issue caused videoconference connection failures affecting 18% of scheduled sessions over a 6-week period. Completion rate fell 8.6pp below LCL. Corrective action: CDN migration and backup audio-only failover implemented; completion recovered to baseline within 5 weeks.

2. **Month 14 — iCBT Platform Integration — Asynchronous Option Added (above UCL, 80.8%):** Integration of internet-delivered cognitive behavioural therapy (iCBT) as an asynchronous complement to live sessions — allowing patients to complete module work between appointments — improved engagement and reduced no-shows. Completion rate rose 8.4pp above UCL. Signal sustained for 5 consecutive months.

3. **Month 22 — Summer Provider Shortage (below LCL, 63.6%):** Seasonal provider availability reduction during summer months (August–September) combined with an above-average demand period created session assignment gaps. Completion fell 8.8pp below LCL as sessions were cancelled due to provider unavailability. Corrective action: minimum summer provider coverage thresholds added to network contracts.

---

## Key Findings & Impact

- EAP utilization averaged 14.2% — above the CAMH benchmark of 8–10% for employer-sponsored programmes, confirming CloudMD's platform engagement effectiveness.
- Segmentation of the COVID surge and hybrid work wave as distinct peaks was only possible through SPC — traditional quarterly reporting masked the two separate demand drivers within an 18-month elevated period.
- iCBT integration drove the largest sustained completion improvement (+8.4pp), with an estimated 42 additional completed mental health sessions per month at the observed cohort volume.
- Post-normalization substance use persistence finding (12% above baseline) flagged to plan sponsors as a clinical priority, informing targeted substance use EAP programme investment.
