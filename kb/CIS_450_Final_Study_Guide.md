# CIS 450: Information Systems Project Management — Final Exam Study Guide
**Course:** CIS 450 01 – Information Systems Project Management (Fall 2026)  
**Instructor:** Prof. Craig P. Clay (`claycr@gvsu.edu`)  
**Target Output Directory:** `00. Fall 2026 Class Stuf/_FINALS`  
**Primary Source Material:** *Information Technology Project Management* (5th Edition) — Jack T. Marchewka; *PMBOK® Guide* (6th/7th Editions); Prof. Clay's Lecture Decks, Review Packets (`Exam 1 Review`, `Exam 2 Review`, `Quality Management`, `Communications & Stakeholders`), In-Class Raw Lecture Notes (Nov 16, Nov 18, 2026), and Prep Sheets.

---

## 1. Exam Structure, Logistics & Coverage Blueprint

* **Exam Scope & Synthesis:**
  * CIS 450 has covered the entire Project Life Cycle (PLC) across the semester.
  * **Midterm 1:** Covered Chapters 1–4 (Foundations, Methodologies, MOV & Business Case, Project Infrastructure).
  * **Midterm 2:** Covered Chapters 5–8 (Scope & WBS, Scheduling, CPM/PERT/CCPM, EVM, and Risk Management).
  * **Final Exam Focus:** **Heavily centers on post-Exam 2 chapters (Chapters 9, 10, 11, 12: Quality Management, Communications & Stakeholder Management, Implementation Cutover, Project Closure & MOV Realization)** while requiring **comprehensive synthesis** across the full project lifecycle.
* **Aids / Policy (Typical Clay Exam Rule):**
  * One 8.5 × 11-inch sheet of paper (cheat sheet, handwritten or typed depending on announced rule; historically one handwritten sheet) + standard financial/scientific calculator.
* **Instructor Emphasis:** Prof. Clay stresses *"Why does this stuff matter?"*, *"Explain how the pieces interrelate"*, and avoiding buzzword regurgitation in favor of business justifications and real-world trade-offs.

---

## 2. Master Final Exam Study Roadmap

```
┌───────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                 THE COMPLETE CIS 450 PM LIFECYCLE                                 │
├────────────────────────────────┬────────────────────────────────┬─────────────────────────────────┤
│     FOUNDATION & DEFINITION    │      PLANNING & EXECUTION      │    CONTROL, QUALITY & CLOSURE   │
├────────────────────────────────┼────────────────────────────────┼─────────────────────────────────┤
│ • MOV: Measurable Value        │ • Scope Boundary & 100% Rule   │ • QA (Verification) vs QC (Val) │
│ • Business Case (ROI, NPV, TCO)│ • WBS & WBS Dictionary        │ • Quality Gurus: Deming, Juran  │
│ • Project Charter & Governance │ • CPM, Float (ES, EF, LS, LF)  │ • 7 Quality Tools & Control Ch. │
│ • Org Structures: Functional,  │ • PERT 3-Point Estimates       │ • EVM: PV, EV, AC, CPI, SPI     │
│   Projectized, Matrix          │ • CCPM Buffers & Parkinson     │ • Mendelow Stakeholder Matrix   │
│ • PLC vs SDLC Integration      │ • Risk Strategies (A-M-T-A)    │ • Implementation: 4 Cutovers    │
│                                │ • Risk Register & Reserves     │ • Closure: 4 Termination Types  │
└────────────────────────────────┴────────────────────────────────┴─────────────────────────────────┘
```

---

## 3. In-Depth Module Technical Outlines

### Module I: Quality Management (Chapter 9 & Lecture Notes)

#### A. Quality vs. Grade (Crucial Distinction)
* **Quality:** The degree to which a set of inherent characteristics fulfills requirements (ISO 9000). Focuses on **conformance to requirements**, performance, safety, and reliability. *"Does it work as intended without defects?"*
* **Grade:** A category or rank assigned to deliverables having the same functional use but different technical characteristics. Focuses on **features, luxury, and intent of design**.
* **The Trade-Off Matrix:**
  * **Low Grade, High Quality (Acceptable / Common):** An iPod Shuffle or budget Android device with minimal features (plays music/makes calls only) that operates with 100% reliability and zero crashes.
  * **High Grade, Low Quality (Unacceptable / Failure):** A luxury sports car (or the classic Pontiac Fiero example discussed in class) packed with cutting-edge electronics and turbochargers that constantly catches fire or breaks down on the highway.
* *Management Lesson:* Low quality is *always* a problem; low grade is not necessarily a problem if it aligns with customer requirements and MOV.

#### B. Quality Assurance (QA) vs. Quality Control (QC)
* **Quality Assurance (QA) — Process & Prevention (Verification):**
  * Focuses on the **processes and procedures** used to create the deliverables.
  * Objective: Prevent defects from entering the product in the first place.
  * Activities: Technical reviews, process audits, compliance standards inspection, quality management plans.
  * Verification question: *"Are we building the product right (following the correct steps and standards)?"*
* **Quality Control (QC) — Product & Detection (Validation):**
  * Focuses on the **actual deliverable** itself.
  * Objective: Detect, identify, and eliminate defects in the deliverable before release to the client.
  * Activities: Unit testing, code inspections, automated test execution, physical measurements, defect logging.
  * Validation question: *"Are we building the right product (does the finished deliverable meet specifications and satisfy client expectations)?"*

#### C. The Quality Gurus & Methodologies
1. **W. Edwards Deming:**
   * 14 Points for Management; emphasis on statistical process control.
   * **PDCA Cycle:** Plan $\rightarrow$ Do $\rightarrow$ Check $\rightarrow$ Act.
   * 85% of quality problems are management/systemic failures; only 15% are worker mistakes.
2. **Joseph Juran:**
   * **The Quality Trilogy:** Quality Planning $\rightarrow$ Quality Control $\rightarrow$ Quality Improvement.
   * Defined quality as **"Fitness for Use"** (conforming to customer needs).
   * Applied the Pareto Principle (the "Vital Few" vs. the "Useful Many").
3. **Philip Crosby:**
   * Defined quality as **"Conformance to Requirements"**.
   * Advocated **"Zero Defects"** and *"Quality is Free"* (the cost of preventing defects is far less than the cost of fixing failures).
4. **Capability Maturity Model / CMMI (5 Levels):**
   * *Level 1 - Initial (Ad hoc, chaotic):* Heroic efforts; processes unpredictable and reactive.
   * *Level 2 - Managed / Repeatable:* Basic project management established; past successes can be repeated on similar projects.
   * *Level 3 - Defined:* Standard organizational processes documented and standardized across all projects.
   * *Level 4 - Quantitatively Managed:* Processes measured using statistical and quantitative controls.
   * *Level 5 - Optimizing:* Continuous process improvement via incremental and innovative technological enhancements.

#### D. The 7 Basic Quality Tools (Memorize Definitions & Use Cases)
1. **Cause-and-Effect Diagram (Ishikawa / Fishbone Diagram):** Identifies potential root causes of a problem categorized across 4M/6M (Manpower, Method, Machine, Material, Measurement, Milieu).
2. **Checksheet (Tally Sheet):** Structured form for gathering and organizing defect data in real time at the point of origin.
3. **Control Chart:** Graphic representation of process performance over time. Contains Centerline (Mean), Upper Control Limit (UCL), and Lower Control Limit (LCL).
   * **Rule of Seven:** If seven consecutive points fall on one side of the mean, the process is out of statistical control due to an assignable non-random cause.
4. **Histogram:** Bar graph showing the frequency distribution of continuous data variables.
5. **Pareto Chart:** Vertical bar chart combined with cumulative percentage line arranged in descending frequency order (illustrates the 80/20 rule: 80% of defects arise from 20% of causes).
6. **Scatter Diagram:** Plots pairs of numerical data to identify relationships and correlations between independent and dependent variables.
7. **Flowchart (Run / Process Map):** Diagrammatic flow of steps showing how inputs transform into outputs, exposing bottlenecks and redundant handoffs.

---

### Module II: Communications & Stakeholder Management (Chapter 8/10)

#### A. The Project Communications Plan
* **Core Elements:**
  * Who needs information? (Stakeholder Identification)
  * What information is required? (Status, variances, decisions, risks)
  * When and how frequently is it delivered? (Daily standup, weekly dashboard, monthly steering meeting)
  * In what format / medium? (Formal report, email summary, dashboard, in-person briefing)
  * Who produces and authorizes it? (Project Manager, communications lead)

#### B. The Stakeholder Management Matrix (Mendelow’s Grid)
Stakeholders are classified across two axes: **Power (Influence)** and **Interest (Stake)**:
```
             HIGH POWER
                 │
   KEEP          │   MANAGE
   SATISFIED     │   CLOSELY
  (High P /      │  (High P /
   Low I)        │   High I)
─────────────────┼─────────────────
                 │
   MONITOR       │   KEEP
  (Low P /       │   INFORMED
   Low I)        │  (Low P /
                 │   High I)
                 │
             LOW POWER
  LOW INTEREST ────────── HIGH INTEREST
```
* **Manage Closely (High Power, High Interest):** Key decision-makers, executive sponsors, primary clients. Require frequent direct engagement, tailored updates, and early alignment on critical risks.
* **Keep Satisfied (High Power, Low Interest):** Regulatory agencies, senior executives in unaffected divisions, institutional gatekeepers. Keep pleased to prevent obstructive vetoes; do not overwhelm with daily operational minutiae.
* **Keep Informed (Low Power, High Interest):** End users, support engineers, subject matter experts. Highly invested; provide detailed progress reports and solicit user feedback to prevent resistance.
* **Monitor (Low Power, Low Interest):** External vendors with minor supplies, general public. Minimal communication effort; track status periodically.

#### C. Confidentiality of Stakeholder Analysis (Prof. Clay High-Yield Lecture Insight)
* **CRITICAL EXAM POINT:** The detailed Stakeholder Analysis table (which logs political stances, hidden agendas, resistance levels, personal conflicts, and influence strategies) is a **strictly confidential, private internal project document**.
* **NEVER distribute the stakeholder analysis to the client, executive board, or general team.** Publishing it violates privacy (contains sensitive personal/political commentary) and can permanently derail stakeholder relationships and sabotage the project.

---

### Module III: Project Implementation & Cutover Strategies (Chapter 10/11)

#### A. The Four Cutover / Implementation Approaches
| Approach | Description | Advantages | Disadvantages / Risks | Ideal Scenario |
|---|---|---|---|---|
| **Direct Cutover** ("Big Bang" / "Cold Turkey") | Old system terminates abruptly; new system goes live instantaneously at a set cutoff time. | Fastest, least expensive; no duplicate entry or data sync overhead. | **Highest risk.** Zero safety net; if new system fails, business operations crash. | Low-criticality systems; systems where legacy and new data structures cannot coexist. |
| **Parallel Implementation** | Both old and new systems run simultaneously for a defined duration until new system stability is proven. | **Safest approach.** Legacy system acts as immediate real-time backup; easy fallback. | **Most expensive & labor-intensive.** Users must enter data twice; massive operational fatigue. | Mission-critical enterprise systems (e.g., core banking, hospital life support). |
| **Phased Implementation** | New system rolled out incrementally in stages (e.g., by module, department, or geographic region). | Mitigates risk by containing failures; lessons learned from early phases improve subsequent rollouts. | Protracted timeline; requires temporary bridge interfaces and middleware between legacy and new components. | Large-scale ERP implementations (e.g., SAP/Oracle) across multinational business units. |
| **Pilot Implementation** | Entire new system deployed to a single isolated branch, office, or small user group before company-wide rollout. | Validates full functionality in real operational conditions with minimal organizational exposure. | Local site may not reflect enterprise complexity; requires distinct support infrastructure for the pilot group. | Retail bank branch rollouts, restaurant chain POS systems. |

---

### Module IV: Project Closure, Evaluation & MOV Realization (Chapter 11/12)

#### A. The Four Project Termination / Closure Types
1. **Normal Closure:** Deliverables completed within scope, schedule, budget, and accepted by customer. Smooth transition to operations.
2. **Premature Closure:** Project terminated early with reduced functionality to capitalize on a market window or due to sudden budget cuts (deliverables pushed to production before full testing).
3. **Perpetual Closure ("The Runaway"):** Project never concludes; continuous scope creep, unapproved enhancements, and shifting objectives prevent formal sign-off.
4. **Failed Project:** Project canceled prior to completion due to technical impossibility, cost/schedule catastrophe, or complete loss of business viability.

#### B. Administrative & Contract Closeout
* Verification that all contractual deliverables are met and formal client sign-off is documented.
* Releasing project resources (equipment, licenses, team members transitioned to new assignments).
* Final vendor payments processed and contracts formally closed.
* Archiving project documentation, schedules, risk logs, and audit files.

#### C. Post-Project Evaluation & MOV Realization
* **Project Retrospective / Post-Mortem:** Conducted immediately post-closure with the project team. Identifies *"What went well?"*, *"What went poorly?"*, and *"Lessons learned"* for the organization's historical database.
* **Third-Party Project Audit:** Objective review by independent auditors assessing process compliance, financial accuracy, and governance adherence.
* **MOV Evaluation (Value Realization):**
  * **Cannot be assessed on go-live day!**
  * Business value (increased revenue, reduced processing time, expanded customer base) takes weeks or months of active operational run-time to manifest.
  * Formal review scheduled 3 to 6 months post-implementation involving the Project Sponsor, Business Owner, and PM to compare measured business results against the original Business Case MOV baseline.

---

### Module V: Core Midterm Synthesis & Calculation Engines (Chapters 1–8)

#### A. Measurable Organizational Value (MOV) & Business Case
* **MOV Criteria:** Measurable, Agreed Upon, Verifiable, Provides Value to Organization.
* **Financial Metrics:**
  * **Payback Period:** $\text{Payback Period} = \frac{\text{Initial Investment}}{\text{Net Annual Cash Flow}}$
  * **Return on Investment (ROI):** $\text{ROI} = \frac{\text{Net Project Benefits (Total Benefits - Total Costs)}}{\text{Total Costs}} \times 100\%$
  * **Net Present Value (NPV):** $\text{NPV} = \sum_{t=1}^{n} \frac{CF_t}{(1 + r)^t} - I_0$

#### B. CPM & Network Analysis (AON Diagrams)
* **Forward Pass (Early Start & Early Finish):**
  * $EF = ES + \text{Duration}$
  * For successor activity: $ES = \max(\text{EF of all immediate predecessors})$
* **Backward Pass (Late Start & Late Finish):**
  * $LS = LF - \text{Duration}$
  * For predecessor activity: $LF = \min(\text{LS of all immediate successors})$
* **Float / Slack:** $\text{Float} = LS - ES = LF - EF$
* **Critical Path:** Sequence of dependent activities with **$\text{Float} = 0$**. It represents the longest path through the network and determines the shortest possible project completion duration.

#### C. Earned Value Management (EVM) Formulas Master Table
| Metric | Acronym | Formula | Interpretation |
|---|---|---|---|
| Planned Value | **PV** | $\text{Budget} \times \% \text{Planned}$ | Value of work scheduled to be completed |
| Earned Value | **EV** | $\text{Budget} \times \% \text{Actually Completed}$ | Budgeted value of work actually completed |
| Actual Cost | **AC** | Sum of actual funds expended | Total cost incurred for work completed |
| Cost Variance | **CV** | $EV - AC$ | $>0$ Under budget; $<0$ Over budget |
| Schedule Variance | **SV** | $EV - PV$ | $>0$ Ahead of schedule; $<0$ Behind schedule |
| Cost Performance Index | **CPI** | $\frac{EV}{AC}$ | $>1.0$ Cost efficient; $<1.0$ Inefficient |
| Schedule Performance Index | **SPI** | $\frac{EV}{PV}$ | $>1.0$ Schedule efficient; $<1.0$ Behind schedule |
| Estimate at Completion | **EAC** | $\frac{BAC}{CPI}$ (at current burn) | Projected total cost at project finish |

#### D. Risk Response Strategies
* **Negative Risks (Threats):** **Avoid** (eliminate root cause), **Mitigate** (reduce probability/impact), **Transfer** (shift liability to 3rd party via insurance or fixed-price contract), **Accept** (active contingency reserve or passive absorption).
* **Positive Risks (Opportunities):** **Exploit** (ensure occurrence), **Enhance** (increase probability/impact), **Share** (partner with 3rd party), **Accept** (take advantage if it happens).

---

## 4. Key Distinctions & High-Yield Comparison Tables

### Table 1: QA vs. QC Summary
| Characteristic | Quality Assurance (QA) | Quality Control (QC) |
|---|---|---|
| **Focus** | Process-oriented | Product / Deliverable-oriented |
| **Timing** | Proactive (during development) | Reactive (post-development / testing) |
| **Goal** | Defect Prevention | Defect Detection |
| **Philosophical Query** | "Are we building the product right?" (Verification) | "Are we building the right product?" (Validation) |
| **Key Actions** | Audits, methodology enforcement, training | Testing, code inspections, walk-throughs |

### Table 2: Project Life Cycle (PLC) vs. System Development Life Cycle (SDLC)
| Attribute | Project Life Cycle (PLC) | System Development Life Cycle (SDLC) |
|---|---|---|
| **Scope** | Manages the overall project from concept to closure. | Manages the engineering/technical creation of the software system. |
| **Phases** | Define Goal (MOV) $\rightarrow$ Plan $\rightarrow$ Execute $\rightarrow$ Close $\rightarrow$ Evaluate. | Requirements $\rightarrow$ Design $\rightarrow$ Development $\rightarrow$ Testing $\rightarrow$ Deployment. |
| **Relationship** | The SDLC is embedded as the core execution engine inside the PLC's Execute phase. | Focuses strictly on product deliverables, not budgets, charters, or stakeholder politics. |

---

## 5. Active Recall & Exam Essay Practice

1. **Scenario Essay: Implementing a Hospital Patient Records System**  
   * **Prompt:** A regional hospital system is replacing its electronic health record (EHR) database across 12 facilities. The Chief Medical Officer advocates for a Direct Cutover over a holiday weekend to minimize administrative confusion. You are the Senior PM. How do you respond?  
   * **Model Answer:** Direct cutover in a healthcare hospital setting represents unacceptable, catastrophic operational risk. If the system fails or corrupts records at go-live, patient lives are immediately endangered and clinical care ceases. I would recommend a **Phased or Pilot implementation**. A single non-emergency clinic should act as a Pilot site to refine data migration workflows and user training. Once stabilized, roll out department-by-department with a brief **Parallel run** for critical intensive-care medication records, ensuring a guaranteed fallback if glitches emerge.

2. **Calculation Practice: EVM Health Check**  
   * **Problem:** A project has a Total Budget at Completion (BAC) of $100,000. At Day 30, Planned Value (PV) = $50,000. The team has actually completed 40% of the project work, and total Actual Cost (AC) to date is $60,000.  
   * **Calculation:**  
     * $EV = 40\% \times \$100,000 = \$40,000$  
     * $CV = EV - AC = \$40,000 - \$60,000 = -\$20,000$ (Over budget by $20,000)  
     * $SV = EV - PV = \$40,000 - \$50,000 = -\$10,000$ (Behind schedule by $10,000 worth of work)  
     * $CPI = \frac{EV}{AC} = \frac{40,000}{60,000} = 0.67$ (Spending $1.00 to achieve $0.67 of value)  
     * $SPI = \frac{EV}{PV} = \frac{40,000}{50,000} = 0.80$ (Progressing at 80% of planned pace)  
     * $EAC = \frac{BAC}{CPI} = \frac{100,000}{0.67} = \$149,253.73$ (Project will cost ~150% of budget if trends continue).

3. **Discussion Question: Why is the Stakeholder Analysis kept private?**  
   * **Model Answer:** The stakeholder analysis documents subjective and politically sensitive assessments: individual power levels, emotional investment, potential blockers, hidden agendas, and tactics to influence key stakeholders. If shared, it can damage interpersonal trust, ignite organizational politics, alienate skeptical executives, and destroy team collaboration.

---

## 6. High-Density Cheat Sheet Summary
* **Quality vs. Grade:** Quality = conformance to specifications & zero defects; Grade = feature quantity/richness.
* **QA vs. QC:** QA = Verification (process/prevention); QC = Validation (product/detection).
* **Mendelow Matrix:** High P / High I = Manage Closely; High P / Low I = Keep Satisfied; Low P / High I = Keep Informed; Low P / Low I = Monitor.
* **Implementation Strategies:** Direct (fastest, maximum risk), Parallel (safest, most expensive), Phased (incremental, requires bridge software), Pilot (test site first).
* **Closure Types:** Normal, Premature, Perpetual (never-ending scope creep), Failed.
* **EVM Metrics:** $CV = EV - AC$; $SV = EV - PV$; $CPI = EV / AC$; $SPI = EV / PV$; $EAC = BAC / CPI$.
* **Critical Path:** Sequence of tasks with Float = 0 ($Float = LS - ES = LF - EF$).
* **MOV Requirement:** Must be quantifiable, agreed upon, verifiable, and evaluated 3–6 months post-closure.
