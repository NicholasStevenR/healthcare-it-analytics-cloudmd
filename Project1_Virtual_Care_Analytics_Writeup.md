# Project 1: Virtual Care Consultation Volume and Same-Day Appointment Analytics

**Employer:** CloudMD | **Role:** Data Analyst, Virtual Care Platform Analytics
**Methods:** XmR Control Chart (Monthly Consultation Volume) + p-Chart (Same-Day Appointment Rate)
**Tools:** Python (numpy, matplotlib), SPC, CPSO Virtual Care Standard, provincial fee code frameworks

---

## Business Context

CloudMD's virtual care platform delivers primary care, mental health, specialist, and chronic disease management consultations to employer group plan members and provincial program beneficiaries across Canada. Monthly consultation volume and same-day appointment availability are primary platform quality and capacity KPIs aligned to CPSO virtual care standards and provincial fee code frameworks. This project applied SPC to 24 months of platform data spanning primary care (42.4%), mental health (28.4%), specialist (18.4%), and chronic care (10.8%) service lines to identify demand and capacity variation drivers.

---

## XmR Analysis: Monthly Virtual Consultation Volume (X-bar = 28,420)

The Individual (X) chart tracked total virtual consultations completed per month. Control limits: X-bar ± 3σ (σ = MR-bar / 1.128).

**Out-of-Control Events:**

1. **Month 4 — COVID-19 Lockdown Surge (above UCL, 44,800):** Provincial COVID lockdowns drove a 57.7% above-UCL surge in virtual care demand as in-person clinic access was suspended across Ontario, BC, and Alberta. Platform capacity was expanded within 10 days by onboarding 84 additional contracted providers through the CloudMD provider network.

2. **Month 13 — Provincial Virtual Care Fee Code Expansion (above UCL, 42,200):** Ontario and BC implemented expanded virtual care fee codes covering specialist consultations and mental health services previously excluded from provincial billing. Monthly volume rose 48.5% above X-bar as new service lines were activated. This was a structural volume increase — not demand-driven — confirmed by the sustained signal over 5 months.

3. **Month 21 — Post-Lockdown In-Person Rebound (below LCL, 19,400):** As provincial restrictions lifted and in-person clinics fully reopened, virtual care demand normalised faster than forecast. Volume fell 31.7% below X-bar. Analysis segmented the decline: primary care (-48%) drove most of the reduction while mental health consultations declined only 12%, informing a strategic pivot toward mental health service expansion.

---

## p-Chart Analysis: Same-Day Appointment Availability Rate (p-bar = 84.2%, n = 2,000/month)

The p-chart tracked the proportion of appointment requests fulfilled on the same day. UCL/LCL: p-bar ± 3√(p-bar(1−p-bar)/n).

**Out-of-Control Events:**

1. **Month 5 — COVID Demand Surge Exceeds Provider Capacity (below LCL, 78.2%):** The Month 4 volume surge exhausted same-day provider availability within 3 weeks. Same-day rate fell 6.0pp below LCL as wait times extended to 2–4 days. Corrective action: 84 additional providers onboarded; asynchronous messaging introduced as overflow option.

2. **Month 14 — AI Triage v2.0 Priority Queue (above UCL, 90.4%):** Deployment of CloudMD's AI triage engine v2.0 — intelligently routing urgent cases to next-available providers and deferring non-urgent requests — drove same-day availability 6.2pp above UCL. Signal sustained for 6 consecutive months, validating the AI routing investment.

3. **Month 22 — Provider Contract Renewal Gap (below LCL, 78.4%):** A 6-week provider contract renewal process left 34 provider positions temporarily unfilled. Same-day availability fell 5.8pp below LCL. Corrective action: evergreen contract renewal process implemented to eliminate renewal gap.

---

## Key Findings & Impact

- COVID lockdown drove the largest single volume surge (+57.7%) but was matched within 10 days by provider network expansion — demonstrating platform elasticity.
- Post-lockdown segmentation analysis revealed mental health volume declined 12% vs. primary care -48%, directly informing the strategic decision to expand the mental health service line.
- AI triage v2.0 produced a sustained +6.2pp same-day availability improvement — at 2,000 requests/month, this represents approximately 124 additional patients per month receiving same-day care.
- SPC findings presented to provincial health ministry stakeholders as evidence for the provincial virtual care fee code expansion business case.
