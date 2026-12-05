# CIS 460: Management of Information Systems — Final Exam Study Guide
**Course:** CIS 460 01 – Management of Information Systems (Fall 2026)  
**Instructor:** Prof. Craig P. Clay (`claycr@gvsu.edu`)  
**Target Output Directory:** `00. Fall 2026 Class Stuf/_FINALS`  
**Primary Source Material:** *The Adventures of an IT Leader* (Updated Edition) — Robert D. Austin, Richard L. Nolan, Shannon O'Donnell (Chapters 1–18); *Principles of Management* (OpenStax); In-Class Raw Lecture Transcripts and Discussions; Weekly Prep Sheets & Survey Questions (Weeks 1–13); Midterm Exam Packet & Cheatsheet Resources.

---

## 1. Exam Structure, Logistics & Core Philosophy

* **Syllabus Policy:** The official CIS 460 syllabus explicitly confirms:  
  > *"There will be two exams administered during the semester. The final exam will be a cumulative exam."*
* **Weight:** **35% of your final semester grade.**
* **Instructor Core Philosophy & Grading Criteria:**
  * *"Business education is not about finding the right answers… It’s about knowing [learning] what questions to ask."*
  * *"The objective when learning this material is to be able to justify whichever opinion you form with the theory and examples discussed in class."*
  * *"Remember that 'this is business, not personal' and therefore your answers must be based on solid business logic and not on emotional responses."*
* **Expected Exam Format:**
  * Scenario-based case questions, executive dilemma analyses, and short essays simulating C-suite briefings.
  * You will be evaluated on your ability to synthesize narrative events from *The Adventures of an IT Leader* with formal management theory (*Principles of Management*, governance frameworks, risk models, and IT strategy).

---

## 2. Master Final Exam Study Roadmap

```
┌───────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   CIS 460 C-SUITE LEADERSHIP MAP                                  │
├────────────────────────────────┬────────────────────────────────┬─────────────────────────────────┤
│    STRATEGY, BUDGET & VALUE    │     OPERATIONS, CRISIS & MGT   │      ARCHITECTURE & EVOLUTION   │
├────────────────────────────────┼────────────────────────────────┼─────────────────────────────────┤
│ • Carr's "IT Doesn't Matter"   │ • Runaway Projects (Ch 5)      │ • Emerging Tech (Hype Cycle)    │
│ • Qualifiers vs Competers      │ • Governance & Steering Com.   │ • Cloud Computing Trade-offs    │
│ • CapEx vs OpEx & Chargebacks  │ • Crisis & Cyber Breach (Ch 8) │ • Enterprise Standardization    │
│ • The Iceberg Model of IT Cost │ • Board & C-Suite Politics     │ • Managing IT Talent/Superstars │
│ • Technical Debt & Services    │ • Managing Your Boss (Ch 12)   │ • Innovation: Driver or Enabler?│
│   Factory Infrastructure       │ • Vendor Outsourcing & SLAs    │ • Risk: "Was Williams Right?"   │
└────────────────────────────────┴────────────────────────────────┴─────────────────────────────────┘
```

---

## 3. Chapter-by-Chapter Analytical Deep-Dive (*The Adventures of an IT Leader*)

### Part I: Foundations of IT Leadership (Chapters 1–4)

#### Chapter 1: The New CIO
* **Core Plot:** Jim Barton, a talented line business manager with a track record of operational execution in operations and loans, is summoned by CEO Carl Williams and unexpectedly appointed CIO of IVK Financial Services. Barton’s immediate reaction: *"I don’t know anything about IT."*
* **Key Lessons & Theory:**
  * *Why appoint a business manager over a technical expert?* Organizations frequently fail in IT not because of technical incompetence, but because of a failure to align IT capabilities with strategic business goals.
  * Technical managers often get trapped in architectural weeds; a business-minded CIO acts as an organizational translator who speaks the language of revenue, margin, risk, and ROI.
  * **KWYDK ("Know What You Don't Know"):** A leader does not need to know how to write code or configure a router; they must know how to ask probing questions of those who do, evaluate their credibility, and manage technical talent effectively.

#### Chapter 2: CIO Leadership
* **Core Plot:** Barton meets with his direct reports (Bernie Ruben, Rajiv, Geisler) and external mentors. He realizes managing IT is fundamentally different from managing a factory or branch office.
* **Key Lessons & Theory:**
  * *"Managing IT is about managing people who manage IT."*
  * Highly specialized technical contributors (developers, DBAs, sysadmins) have distinct professional cultures, high mobility, and resist traditional command-and-control hierarchies.
  * The CIO’s job is to build a high-trust environment, shield engineers from political infighting, and articulate the strategic *"Why"* behind organizational mandates.

#### Chapter 3: The Cost of IT & Strategic Alignment
* **Core Plot:** Barton analyzes IVK's IT spending and is confronted with Nicholas Carr’s controversial Harvard Business Review article: *"IT Doesn't Matter"*.
* **Key Lessons & Theory:**
  * **Nicholas Carr's Thesis:** IT has become an ubiquitous, commoditized utility (like electricity or rail transit). As technology becomes accessible to all competitors, proprietary advantage vanishes. Therefore, companies should spend the minimum required to avoid operational disadvantage.
  * **The Counter-Argument (Qualifiers vs. Competers):**
    * **Qualifiers (Baseline / Table Stakes):** Standardized systems required just to participate in an industry (e.g., payroll, standard general ledger, email, regulatory reporting). These must be managed for maximum cost efficiency and reliability.
    * **Competers (Strategic Differentiators):** Proprietary, customized IT capabilities that create unique customer value, optimize pricing, or accelerate speed-to-market. These justify premium investment.
  * **The Iceberg Model of IT Costs:**
    * **70–80% (Below the waterline):** "Keep the lights on" (KTLO) / operational run-rate costs (maintenance, server hosting, licenses, patching, help desk).
    * **20–30% (Above the waterline):** Discretionary strategic new project investments.
    * *Management Trap:* Cutting the IT budget blindly by 10% often starves the strategic 20%, because the 80% operational run-rate cannot be trimmed without collapsing critical operations.

#### Chapter 4: The IT Budget
* **Core Plot:** Barton reviews how IT is funded across IVK's business units.
* **Funding Models & Trade-Offs:**
  * **Corporate Overhead (Centralized):** IT budget funded directly from general corporate funds; business units view IT services as "free".
    * *Consequence:* Infinite demand; business units demand endless custom software because they bear no direct P&L cost.
  * **Direct Chargeback:** Business units are billed for every CPU cycle, help desk call, and development hour.
    * *Consequence:* High administrative friction; business units avoid necessary enterprise upgrades, create Shadow IT, and argue over every invoice.
  * **Allocation Model:** Budget allocated based on agreed business drivers (e.g., headcount, transaction volume, revenue percentage). Balances accountability with predictability.

---

### Part II: Execution, Governance & Crisis Management (Chapters 5–9)

#### Chapter 5: Project Management & The Runaway Project
* **Core Plot:** The Infrastructure Replacement (IR) / Customer Relationship Management project is in catastrophic trouble under IT Project Manager Davies and Business Unit Head Geisler. Budget is burning rapidly, deadlines are slipping, and requirements are constantly ballooning.
* **Key Lessons & Theory:**
  * **Scope Creep vs. Scope Grope vs. Scope Leap:**
    * *Scope Creep:* Gradual, unapproved additions of small features.
    * *Scope Grope:* Inability of the team to define what the project is supposed to accomplish.
    * *Scope Leap:* Fundamental change in the project’s strategic vision midway through execution.
  * **Salvage vs. Terminate:** Barton steps in, halts the blame-shifting between Davies (IT) and Geisler (Business), freezes requirements, cuts non-essential scope to preserve the hard go-live date, and enforces accountability.

#### Chapter 6: IT Priorities & Governance
* **Core Plot:** Barton establishes an IT Steering Committee composed of C-level business unit leaders to decide which IT projects get funded.
* **Key Lessons & Theory:**
  * **Why IT Leaders Should Never Prioritize Projects Alone:** If the CIO decides which business unit's project gets funded, the CIO becomes the organizational scapegoat when unselected units fail to hit their performance goals.
  * **Governance Mechanism:** Business unit leaders must sit in the same room, review enterprise constraints, and prioritize projects together using mechanisms like **Dot-Voting** or Prioritization Matrices.
  * Forces business leaders to negotiate trade-offs: *"If we fund Marketing's mobile app, Loans must delay their underwriting overhaul."*

#### Chapter 7: IT Infrastructure & The "Services Factory"
* **Core Plot:** Barton discovers IVK's IT infrastructure is a tangled mess of legacy spaghetti code, obsolete databases, and brittle integrations.
* **Key Lessons & Theory:**
  * **Technical Debt:** The compounding cost of taking technical shortcuts (choosing quick, cheap fixes today instead of robust architecture) that requires immense interest payments in future maintenance and operational instability.
  * **The "Lean Services Factory":** IT operations should be treated as a precision manufacturing plant delivering standardized, repeatable, modular services (APIs, compute capacity, storage) with high reliability and low unit cost.

#### Chapter 8: Crisis Management (The Security Breach)
* **Core Plot:** IVK suffers a major cybersecurity breach and service outage during normal trading hours. Attackers compromise customer accounts and cause systemic network crashes. The C-suite panics; board members demand immediate answers.
* **Key Lessons & Theory:**
  * **Situational Awareness & Psychological Safety:** In the opening hours of a crisis, initial reports are almost always incomplete or flatly wrong. The leader’s role is to maintain calm, establish a war room, prevent premature public statements, and insulate engineers from executive rage so they can diagnose the root cause.
  * **The Blame Game Trap:** Trying to assign blame during the active phase of an incident shuts down communication; technical staff hide mistakes out of fear rather than revealing crucial diagnostic facts.

#### Chapter 9: Damage Control & Board Communications
* **Core Plot:** Barton must brief the Board of Directors and coordinate with legal counsel and PR regarding public disclosures and SEC filings.
* **Key Lessons & Theory:**
  * **Communicating with the Board:** Directors do not care about port numbers, firewall logs, or TCP flags. They care about:
    1. Financial impact & business interruption.
    2. Regulatory compliance (SEC, Sarbanes-Oxley, privacy laws) and legal liability.
    3. Reputational damage & customer retention.
    4. Remediation plan & root cause prevention.
  * **Transparency vs. Premature Disclosure:** Disclosing unverified facts can trigger shareholder lawsuits and panic; concealing verified breaches creates severe criminal liability under federal disclosure laws.

---

### Part III: Sourcing, Culture & Politics (Chapters 10–14)

#### Chapter 10: Vendor Management & Sourcing
* **Core Plot:** Barton evaluates proposals to outsource significant portions of IVK’s IT operations offshore.
* **Key Lessons & Theory:**
  * **Sourcing Dilemma:** Sourcing is not an "all-or-nothing" decision.
  * **Commodity vs. Differentiating Capabilities:** Never outsource core intellectual property, customer-differentiating logic, or strategic decision-making. Only outsource standardized, commodity functions where external vendors possess superior economies of scale.
  * **The Hidden Costs of Outsourcing:** Contract governance, SLA enforcement, cultural alignment, knowledge transfer overhead, and vendor lock-in.

#### Chapter 11: Managing IT Talent
* **Core Plot:** Barton navigates the eccentricities, compensation expectations, and career goals of technical specialists.
* **Key Lessons & Theory:**
  * **The "Superstar" Dilemma:**
    * *Pros:* Top 1% engineers produce $5\times$ to $10\times$ the output of average developers.
    * *Cons:* Often toxic to team culture, reject standardization, write undocumented "clever" code that only they understand, and create massive organizational risk when they leave.
  * Management strategy: Balance high performers with team players; enforce coding standards, peer review, and shared documentation.

#### Chapter 12: Communication & Managing Your Boss
* **Core Plot:** Barton masters how to interact with CEO Carl Williams, CFO Maggie, and COO Ruben.
* **Key Lessons & Theory:**
  * **Managing Upwards:** Understand the CEO’s primary pressures, strategic vision, and risk appetite. Never bring problems to an executive without bringing at least two actionable solutions and a recommendation.
  * **Sideways & Diagonal Communication:** Building horizontal alliances with the CFO, General Counsel, and business unit heads before major board or budget meetings guarantees cross-functional backing.

#### Chapter 13 & 14: Emerging Technologies & Consumerization
* **Gartner Hype Cycle:** Innovation Trigger $\rightarrow$ Peak of Inflated Expectations $\rightarrow$ Trough of Disillusionment $\rightarrow$ Slope of Enlightenment $\rightarrow$ Plateau of Productivity.
* **Adoption Timing:** Early adopters gain first-mover advantage but pay immense learning costs; fast followers let others fail, adopting once technology matures.
* **Shadow IT & Consumer Tech:** Banning mobile devices and cloud tools outright drives employees underground; smart CIOs establish clear guardrails, API boundaries, and security policies that enable safe adoption.

---

### Part IV: Enterprise Evolution & Risk Management (Chapters 15–18)

#### Chapter 15: Cloud Computing & Agility
* **SaaS, PaaS, IaaS:** Trading fixed Capital Expenditures (CapEx) for variable Operational Expenditures (OpEx).
* **Trade-Offs:** Agility and rapid scalability vs. loss of direct operational control, data sovereignty concerns, and potential long-term vendor lock-in.

#### Chapter 16: Standardization (Enterprise Architecture)
* **The Standardization Dilemma:**
  * *Benefits:* Reduced system complexity, lower maintenance costs, easier interoperability, unified security enforcement, simplified vendor management.
  * *Drawbacks:* Reduces local business unit agility; prevents specialized business units from using specialized tools best suited for their unique markets.
  * *Balance:* Standardize the core infrastructure platform ("the plumbing") while allowing flexibility at the business application and presentation layer.

#### Chapter 17: Innovation — "Does IT Drive Business or Does Business Drive IT?"
* **The Bi-Directional Engine:**
  * Historically, business strategy drove IT requirements (business asks, IT builds).
  * Today, emerging technology capabilities (AI, blockchain, cloud elasticity) fundamentally shape and redefine new business models (IT enables products that business leaders did not know were possible).
  * *Incubation:* Creating small, decoupled innovation sandboxes where experimentation is cheap and failure is tolerated.

#### Chapter 18: Managing Risk — "Was Williams Right?" (Week 13 Capstone Debate)
* **Core Narrative:** Following the crisis and extensive security audits, Barton and security consultants recommend a comprehensive, multi-million-dollar cybersecurity overhaul. CEO Carl Williams reviews the proposal and makes the startling decision to **"Do Nothing"** (or approve only minimal mandatory compliance fixes), rejecting the large expenditure.
* **The Debate: Was Williams Right?**
  * **Arguments Supporting Williams:**
    * **Risk Appetite & Capital Allocation:** Executives manage finite capital. Spending millions to achieve an incremental reduction in low-probability risk starves strategic business growth.
    * **Cost of Mitigation vs. Expected Loss:** If mitigating a risk costs $10M, but the probabilistic loss of an incident is $2M, spending $10M is irrational business stewardship.
    * **Executive Poker Analogy:** Executive leadership is decision-making under uncertainty. You cannot eliminate all risk; you manage the odds, accept residual risk, and preserve capital for high-return ventures.
  * **Arguments Against Williams:**
    * **Catastrophic Tail Risk:** In cybersecurity and finance, tail risk can be existential. A single breach can destroy corporate reputation, result in regulatory fines, and collapse customer trust.
    * **Negligence & Board Liability:** Knowingly ignoring identified vulnerabilities exposes the CEO and Board to severe shareholder derivative lawsuits.
  * **Synthesized Executive Verdict:** Williams was right *strategically* to challenge the tech team's quest for "perfect security" (which is an impossible myth), but wrong *operationally* if he failed to address basic cyber hygiene that leaves the enterprise exposed to low-effort, high-impact exploits.

---

## 4. Key Management Frameworks & Theory (*Principles of Management*)

### A. POLC Framework
1. **Planning:** Defining organizational goals and determining future actions (Strategic, Tactical, Operational).
2. **Organizing:** Designing organizational structure, allocating human/technical resources, establishing workflows.
3. **Leading:** Motivating teams, managing interpersonal dynamics, communicating strategic vision, resolving conflict.
4. **Controlling:** Measuring actual performance against baselines, identifying variances, implementing corrective action.

### B. Change Management (Kotter’s 8 Steps)
1. Establish a sense of urgency.
2. Form a powerful guiding coalition.
3. Create a strategic vision.
4. Communicate the vision.
5. Empower others to act on the vision.
6. Plan for and create short-term wins.
7. Consolidate gains and produce more change.
8. Anchor new approaches in the corporate culture.

---

## 5. Active Recall Question Bank & Executive Case Scenarios

1. **Case Dilemma: Carr's "IT Doesn't Matter"**  
   * **Question:** A newly appointed CFO argues at a budget meeting: *"Nicholas Carr proved that IT is just a commodity utility like electricity. We should cut our IT development budget in half and buy off-the-shelf software."* How should the CIO respond?  
   * **Model Answer:** The CIO should acknowledge Carr’s premise for **qualifier / commodity systems** (e.g., payroll, ERP) where standard off-the-shelf software should be used to minimize costs. However, the CIO must refute applying this to **competers**. When technology is tightly integrated with unique business processes, proprietary data analytics, or proprietary customer interfaces, IT creates sustainable competitive advantages. Cutting development blindly surrenders differentiation to competitors.

2. **Governance Dilemma: The Scope Conflict**  
   * **Question:** In Chapter 5, who was primarily to blame for the runaway IR project—Davies (the technical PM) or Geisler (the business unit head)?  
   * **Model Answer:** Both shared responsibility, but the failure was rooted in **governance failure**. Geisler continually added scope without acknowledging budget/schedule trade-offs. Davies failed to push back with objective impact analyses, allowing scope grope to derail execution. The ultimate responsibility lies with executive leadership for failing to enforce a clear Project Charter and Change Control Board.

3. **Risk Management Essay: "Was Williams Right?"**  
   * **Question:** Present a structured argument evaluating CEO Carl Williams’s decision to reject the security upgrade in Chapter 18.  
   * **Model Answer:** Williams was fundamentally correct in asserting that the executive role is to manage risk under uncertainty rather than eliminate it at infinite cost. If the proposed spend exceeded the expected value of potential loss, rejecting the proposal was financially sound. However, Williams erred if he conflated strategic risk tolerance with willful blindness toward known regulatory and operational vulnerabilities that could destroy customer trust. An optimal decision would have funded high-impact, low-cost architectural hardening while accepting low-probability residual risks.

---

## 6. High-Density Cheat Sheet Summary
* **Barton’s Law:** Managing IT is about managing the people who manage IT.
* **KWYDK:** Know What You Don't Know; ask probing questions, demand clear business rationales.
* **Qualifiers vs. Competers:** Qualifiers = Table stakes, minimize cost; Competers = Strategic advantage, maximize differentiation.
* **The Iceberg Model:** 70–80% operational run-rate (KTLO) vs. 20–30% strategic discretionary growth.
* **Funding Models:** Corporate Overhead (Infinite demand), Direct Chargeback (High friction/Shadow IT), Allocation (Shared predictability).
* **Steering Committee Rule:** Business leaders must prioritize IT projects together; the CIO must never decide alone.
* **Technical Debt:** The compounding operational cost of taking short-term architectural shortcuts.
* **Crisis Rule:** Situational awareness first; never assign blame during active emergency response.
* **Board Communication:** Never talk bits/bytes; focus on financial impact, regulatory liability, and remediation timelines.
* **Standardization Paradox:** Simplifies architecture and cuts costs, but can restrict business unit innovation.
* **Williams' Decision (Ch 18):** Executive leadership balances risk vs. return; perfect security is a financial myth, but negligence is fatal.
