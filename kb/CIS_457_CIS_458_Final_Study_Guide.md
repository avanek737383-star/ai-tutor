# CIS 457 / CIS 458: System Security — Final Exam Study Guide
**Course:** CIS 457 / CIS 458 – System Security (Fall 2026)  
*(Note: CIS 457 and CIS 458 represent the identical System Security course curriculum)*  
**Instructor:** Prof. Fiyinfoluwa (Folu) Olajide (`olajidfi@gvsu.edu`)  
**Target Output Directory:** `00. Fall 2026 Class Stuf/_FINALS`  
**Final Examination Date & Time:** **Thursday, December 17, 2026 at 8:00 AM** *(Confirmed in Nov 24 Lecture)*  
**Permitted Aids:** **Cheatsheet allowed: Handwritten or Typed, BOTH SIDES, no font/content limits** *(Confirmed in Nov 24 Lecture)*  
**Scope checked:** November 27, 2026 against Prof. Olajide’s `CIS 457 Final Exam Study Guide.pdf`, especially page 4. The PDF confirms the topic scope; it does not specify exam time, permitted aids, question format, or chapter weightings. The date and cheatsheet details above are retained from the existing guide’s Nov 24 lecture notes and are not independently confirmed by this PDF.

**Primary Source Material:** *Computer Security: Principles and Practice* (William Stallings & Lawrie Brown); Course Lecture Slide Decks (Ch 1–12, including `Week 14/Network Security.pdf`); In-Class Raw Lecture Notes (including Nov 24 OS Hardening lecture); Final Exam Practice Questions (`430_Prac_Qs.pdf`; security questions despite the filename; solutions below are study answers, not an instructor answer key); Quiz 1, 2, 3 Study Guides; Lab Exercises (Snort, Nessus, SQL Injection, Buffer Overflows).

---

## 1. Exam Structure, Logistics & Coverage Blueprint

### Professor's PDF coverage checklist

The six areas below are explicitly listed on page 4. Its examples are **sample topics, not an exhaustive question list**. No relative chapter weighting is given.

| Confirmed area | Sample topics in the professor's PDF | Where to study below |
|---|---|---|
| Database Security, Ch. 5 | DBMS architecture, relational database elements, SQL injection | Module IV.A and Module II.C |
| Malicious Software, Ch. 6 | Types of malware | Module IV.B |
| Intrusion Detection and Prevention, Ch. 8 and §9.6 | IDS components, analysis approaches, IPS, Snort, honeypots | Module I |
| Software Security, Ch. 11 | No narrower sample-topic list supplied | Module II; review the full chapter/slides |
| Operating System Security, Ch. 12 | Hardening, Windows, Linux, virtualization, logging | Module III |
| Network Security, Ch. 9 | Firewall types, design goals, network security building blocks | Module V |

The PDF also gives course grade weights: Exam 1 20%, Exam 2 20%, quizzes 5%, labs/assignments 30%, paper presentation 5%, group project 18%, discussion/in-class activity 2%. These are **course weights, not final-exam topic weights**. Its discussion-point table totals 15 points, also not an exam blueprint.

* **Syllabus Policy:** The course syllabus states: *"The first exam will be during the middle week of the semester, serving as a midterm. The second exam will be during the final week, serving as a final exam. Each exam covers the materials presented during the corresponding time period."*
* **Core Post-Midterm Coverage (Primary Focus):**
  1. **Database Security (Ch. 5):** SQL Injection variants, Inference attacks, Database access control & encryption.
  2. **Malicious Software / Malware (Ch. 6):** Viruses, worms, trojans, rootkits, botnets, ransomware, APTs.
  3. **Intrusion Detection & Prevention Systems (Ch. 8 & 9):** HIDS, NIDS, Anomaly vs Signature detection, Honeypots, Snort rules syntax.
  4. **Software Security (Ch. 11):** Buffer overflows (stack/heap), ROP, Format string bugs, ASLR, DEP/NX, Stack Canaries, Input validation, XSS, CSRF, Fuzzing.
  5. **Operating System Security & Hardening (Ch. 12 & Nov 24 Lecture):** NIST SP 800-123 hardening lifecycle, Linux DAC permissions, SUID/SGID/sticky bits, chroot jail sandboxing, Windows patch management (Tanium/WSUS), MBSA, SCT, Virtualization security (NIST SP 800-125).
  6. **Network Security & Firewalls (Ch. 9):** Stateless packet filters, Stateful inspection, Application gateways, DMZ architecture.
* **Midterm Foundational Review Bridge (supplemental; not separately listed on the PDF scope slide):** Core cryptographic concepts (Symmetric AES, Asymmetric RSA/Diffie-Hellman, Hashing SHA-256, HMAC, Digital Signatures) and foundational access control models (DAC, MAC, RBAC, ABAC) form the technical baseline for questions across OS and network security.

---

## 2. Master Final Exam Study Roadmap

```
┌───────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   CIS 457 / 458 SYSTEM SECURITY                                   │
├────────────────────────────────┬────────────────────────────────┬─────────────────────────────────┤
│       DEFENSIVE CONTROLS       │      ATTACKS & SOFTWARE        │      SYSTEM & ARCHITECTURE      │
├────────────────────────────────┼────────────────────────────────┼─────────────────────────────────┤
│ • IDS/IPS: HIDS vs NIDS        │ • Buffer Overflows (Stack/Heap)│ • OS Hardening (NIST SP 800-123)│
│ • Signature vs Anomaly Detect  │ • Defenses: ASLR, Canaries, NX │ • Linux DAC: Chmod, SUID/SGID   │
│ • Snort Syntax: Header & Opts  │ • SQLi: Tautology, Union, Blind│ • Chroot Jails & Sandboxing     │
│ • Firewalls: Stateless, State, │ • Web: XSS (Stored/Reflect/DOM)│ • Scanners: Nessus, Tripwire    │
│   Application Proxy, DMZ       │ • CSRF: Token protection       │ • Virtualization (NIST 800-125) │
│ • Honeypots & Decoy Systems    │ • Malware: Worms, Rootkits, C2 │ • Windows Security: SCT, WSUS   │
└────────────────────────────────┴────────────────────────────────┴─────────────────────────────────┘
```

---

## 3. In-Depth Technical Module Outlines

### Module I: Intrusion Detection & Prevention Systems (Ch. 8 & 9 / Slides)

#### A. Intrusion Detection Architecture
* **Intruder Types:**
  * **Cyber Criminals:** Financially motivated; organized crime syndicates.
  * **Activists (Hacktivists):** Ideologically motivated defacements, leaks, and service disruption.
  * **State-Sponsored / APTs:** Highly resourced, persistent espionage and infrastructure sabotage.
  * **Insiders:** Employees with authorized access who exceed privileges or leak data.
* **HIDS (Host-Based IDS) vs. NIDS (Network-Based IDS):**
  * **HIDS:** Monitors single host system telemetry (system call traces, file integrity, authentication logs `/var/log/auth.log`, Windows Event Viewer). Can detect attacks inside encrypted payloads; cannot observe external network transit.
  * **NIDS:** Monitors raw network traffic across subnets using promiscuous mode NICs or network taps/SPAN ports. Detects network-wide port scans, DoS flooding, and known exploit signatures; blind to encrypted payload traffic (TLS/HTTPS).
  * **Distributed / Hybrid IDS:** Combines host agents and network sensors feeding a centralized security management console (SIEM).

#### IDS Components and Event Flow
* **Sensors / host agents:** Collect network packets or host events.
* **Analysis engine:** Compares events to signatures, behavioral baselines, or protocol expectations; generates detections.
* **Management server:** Coordinates sensors and correlates their reports.
* **Event database / storage:** Retains alerts and supporting evidence.
* **Console / response interface:** Lets analysts review alerts, configure policies, and initiate responses.
* **Flow to remember:** Event source -> sensor/agent -> analysis -> stored alert -> analyst/response. These functions may share one machine or be distributed.
* **Confusion matrix:** True positive = attack correctly alerted; false positive = benign activity alerted; false negative = attack missed; true negative = benign activity correctly allowed. Tune thresholds to balance missed attacks against alert volume.

#### B. Detection Approaches: Signature vs. Anomaly
| Approach | Mechanism | Advantages | Disadvantages |
|---|---|---|---|
| **Signature Detection** | Compares observed events against known threat patterns / byte sequences (like antivirus signatures). | Low false positive rate; fast, deterministic identification of known attacks. | May miss novel attacks and variants that do not match known patterns; a new exploit can still match a broader existing signature. |
| **Anomaly Detection** | Establishes a baseline of "normal" behavior (statistical, machine learning, rules); flags significant deviations. | **Capable of detecting novel / zero-day attacks** without prior signatures. | **High false positive rate**; normal behavioral shifts falsely trigger alarms; high compute overhead. |

* **Stateful protocol analysis:** Tracks protocol state and compares behavior to expected protocol operation. Distinguish this from signatures of known attacks and baselines learned from local activity. Heuristics are broader rules of thumb and are not simply synonymous with exact signatures.

#### C. Intrusion Prevention Systems (IPS) & Honeypots
* **IPS Operation:** Unlike passive IDS (which copies packets via SPAN and sends alerts), an IPS sits **in-line** in the communication path. Can drop malicious packets, terminate TCP connections (TCP RST), or dynamically reconfigure firewall rules.
* **Honeypots & Decoy Systems:**
  * Decoy servers deliberately designed to lure, trap, and study attackers.
  * *Low-Interaction Honeypot:* Simulates specific network services (e.g., Honeyd, Cowrie SSH); low risk, limited data collection.
  * *High-Interaction Honeypot:* Real operating system and services running in an isolated sandbox; high intelligence gathering, higher risk of lateral movement if compromised.

#### D. Snort Rules Anatomy & Parsing (High-Yield Technical Skill)
A Snort rule consists of two parts: the **Rule Header** and **Rule Options**.
```
alert tcp $EXTERNAL_NET any -> $HOME_NET 80 (msg:"WEB-ATTACK SQL Injection"; content:"UNION SELECT"; nocase; sid:1000001; rev:1;)
│────│ ───│ ─────────────│ ───│ ── ────────│ ──│ ─────────────────────────────────────────────────────────────────────────────│
  │     │          │         │   │     │      │                                        │
Action Proto    Src IP    SrcPt Dir Dst IP  DstPt                                 Rule Options
```
* **Rule Actions:** `alert` (generate alert and log), `log` (log packet without alerting), `pass` (ignore/pass matching traffic for detection purposes; does not mean block it), `drop` (block/drop packet in IPS mode), `reject` (drop and send TCP RST or ICMP unreachable).
* **Direction Operator:** `->` (unidirectional traffic), `<>` (bidirectional traffic).
* **Key Rule Options (Enclosed in parentheses):**
  * `msg:"..."`: Text displayed in the security log.
  * `content:"..."`: Specific payload string or hex byte pattern (`|90 90 90|`) to search for.
  * `nocase`: Case-insensitive pattern match.
  * `depth` / `offset`: Search boundaries within the packet payload.
  * `sid`: Snort Rule ID (1–99 reserved, 100–1,000,000 official rules, $\ge 1,000,000$ custom user rules).
  * `rev`: Rule revision number.

---

### Module II: Software Security & Exploitation Mechanics (Ch. 11 / Slides)

#### A. Memory Safety: Stack-Based Buffer Overflows
* **Stack Memory Layout (High to Low Memory):**
  ```
  [ High Memory ]
    Command-line arguments & environment variables
    ───────────────────────────────────────────────
    Call Stack:
      [ Previous Stack Frame ]
      [ Function Arguments ]
      [ Return Address (EIP / RIP) ]   <── TARGET FOR ATTACKER OVERWRITE
      [ Saved Frame Pointer (EBP/RBP)]
      [ Local Variables (Buffers) ]    <── Stack grows toward lower addresses
    ───────────────────────────────────────────────
    Heap (Grows UP toward High Memory)
    BSS / Data Segment
    Text Segment (Executable Code)
  [ Low Memory ]
  ```
* **Layout caveat:** This is a simplified conventional stack diagram; ABI/compiler details vary. In an ordinary array copy, successive bytes are written toward higher addresses, potentially reaching saved control data even though stack allocation grows toward lower addresses.
* **The "Smash the Stack" Mechanism:**
  * Vulnerable C/C++ functions (`strcpy`, `strcat`, `gets`, `sprintf`) copy input without bounds checking.
  * Supplying input larger than the allocated buffer overflows local variable space, overwriting the **Saved Frame Pointer (EBP)** and the **Return Address (EIP)**.
  * Attacker directs EIP to point to malicious shellcode injected into the buffer or into environment variables.
* **Return-Oriented Programming (ROP):**
  * Used when executable memory is blocked (DEP/NX enabled).
  * Attacker chains together small machine instruction sequences already present in existing libraries (e.g., `libc`) that terminate with a `ret` instruction ("gadgets") to execute arbitrary logic.

#### B. Defenses Against Memory Exploitation
1. **ASLR (Address Space Layout Randomization):**
   * Randomizes the memory layout of key program areas (stack, heap, shared libraries) on each execution.
   * Thwarts hardcoded jump targets; attacker cannot reliably predict the address of shellcode or gadgets.
2. **DEP / NX (Data Execution Prevention / No-Execute Bit):**
   * Marks designated data pages (such as the stack) as non-executable. W^X is a related policy forbidding pages from being writable and executable simultaneously; NX alone is not the whole policy.
   * CPU hardware raises an exception if execution is attempted within stack space.
3. **Stack Canaries / Cookies (e.g., GCC StackGuard):**
   * Places a random secret integer on the stack between local buffer variables and the return address.
   * Before returning from the function, the runtime verifies if the canary value was altered. If changed (indicating a buffer overflow), program terminates immediately (`SIGSEGV` / abort).

#### C. Input Validation & Web Application Attacks
* **SQL Injection (SQLi):**
  * *Tautology Attack:* Bypassing authentication using boolean truth: `' OR '1'='1' --`.
  * *Union-Based SQLi:* Appending results from database system catalogs: `' UNION SELECT username, password FROM users --`.
  * *Blind SQLi:* Extracting data character-by-character via boolean responses or database time delays (`pg_sleep()`, `WAITFOR DELAY`).
  * *Defenses:* **Parameterized queries / Prepared Statements** (treats user input strictly as data, never executable syntax), safely parameterized stored procedures, and allow-list validation. Stored procedures that concatenate dynamic SQL remain vulnerable.
* **Cross-Site Scripting (XSS):**
  * *Stored (Persistent) XSS:* Injected script is stored permanently in the database (e.g., comment forum) and served to every visiting user.
  * *Reflected XSS:* Malicious payload is embedded in a link and executed when the victim clicks the URL.
  * *DOM-Based XSS:* Attack executed purely on the client-side DOM in browser JavaScript.
  * *Defense:* Context-aware output encoding, Content Security Policy (CSP), `HttpOnly` cookie flags.
* **Cross-Site Request Forgery (CSRF):**
  * Forces an authenticated browser to submit forged state-changing requests to a trusted application.
  * *Defenses:* Anti-CSRF Synchronizer Tokens (unique, unpredictable per-session tokens), `SameSite=Strict` cookie attributes.

#### D. Software Security Testing & Analysis
* **Fuzz Testing (Fuzzing):** Automated black-box/grey-box testing that inputs randomized, malformed, or invalid data streams to trigger crashes, memory leaks, or assertions.
  * *Mutation-based:* Modifies existing valid samples.
  * *Generation-based:* Constructs inputs based on formal protocol specifications.
* **Static Application Security Testing (SAST):** Source-code scanning without program execution (detects known flaws, dangerous APIs, hardcoded credentials).
* **Dynamic Application Security Testing (DAST):** Operating-state penetration testing from the outside against running applications.

---

### Module III: Operating System Security & Hardening (Ch. 12 & Nov 24 Lecture)

#### A. NIST SP 800-123 OS Hardening Lifecycle
From Prof. Olajide’s Nov 24 lecture notes, securing an OS involves rigorous planning before deployment:
1. **Planning Phase:**
   * Determine system purpose, application inventory, and required services.
   * Categorize user classes and assign privileges.
   * *Core Principle:* **Less software = fewer vulnerabilities = smaller attack surface.**
2. **Initial Installation & Patching:**
   * Install the base OS on an **isolated network segment** to prevent pre-patch compromise.
   * Install **only the absolute minimum components** necessary (uninstalling later often leaves behind configuration artifacts, helper libraries, and orphan accounts).
   * Apply all vendor security patches immediately.
3. **OS Hardening Execution:**
   * Disable or remove all unnecessary services, background daemons, network protocols, and default accounts.
   * Change all default vendor passwords and configuration templates.
   * Implement host-based firewalls and strict access control lists (ACLs).
4. **Maintenance & Monitoring:**
   * Phased, automated patch management.
   * Continuous log monitoring (remember: logging is primarily **reactive/forensic**, not preventive).
   * Scheduled incremental data backups and disaster recovery verification.

#### B. Linux Access Control & Permission Hardening
* **Discretionary Access Control (DAC) & Octal Modes:**
  * Permissions assigned to three categories: **Owner (User)**, **Group**, **Others**.
  * Numerical weights: Read ($r=4$), Write ($w=2$), Execute ($x=1$).
  * Mode `chmod 750 script.sh` $\rightarrow$ Owner: `rwx` (7), Group: `r-x` (5), Others: `---` (0).
* **Special Permission Bits (Crucial for Security Audits):**
  * **SUID (Set User ID - Octal 4000):** Executes with permissions of the file owner (e.g., `passwd` binary runs as root). If a program with SUID is vulnerable to buffer overflow, attacker gains root shell!
  * **SGID (Set Group ID - Octal 2000):** Executes with permissions of the file group, or forces new files in directory to inherit directory group.
  * **Sticky Bit (Octal 1000):** Applied to directories (e.g., `/tmp`); the file owner, directory owner, or a privileged process can delete/rename entries, subject to other permission checks.
* **Chroot Jail (Sandboxing):**
  * Isolate a process by resetting its perceived root directory (`/`) to an isolated subdirectory.
  * Changes pathname resolution but is not a complete security sandbox. Privileged processes or retained file descriptors can permit escape; combine it with privilege dropping and other isolation controls.

#### C. Windows Security & Testing Tools
* **Automated Patch Management:** Enterprise endpoint management systems (e.g., Tanium, Microsoft WSUS, SCCM) push validated patches to prevent unmanaged, vulnerable endpoints.
* **Testing & Integrity Tools:**
  * **Nessus / OpenVAS:** Network and host vulnerability scanning (identifies missing security patches, misconfigurations, default credentials).
  * **Tripwire:** **File Integrity Monitoring (FIM)**; hashes critical system binaries and config files, alerting if unauthorized modifications occur.
  * **Nmap:** Network mapping and port enumeration (identifies listening daemons and service versions).
  * **SCT (Security Compliance Toolkit) & MBSA:** Windows baseline security analyzers against CIS/DoD benchmarks.

#### Logging and Audit Review (explicitly listed in the professor's PDF)
* **Record:** Successful/failed logins, privilege changes, account changes, service events, security alerts, and access to sensitive resources.
* **Useful fields:** Timestamp, host, user/process identity, source address, event type, target, and success/failure. Synchronize clocks so events across hosts can be correlated.
* **Linux:** Review system journal (`journalctl`) and distribution-specific authentication/system logs (for example `/var/log/auth.log` or `/var/log/secure`).
* **Windows:** Review Event Viewer Security, System, and Application logs; configure audit policy for the events needed.
* **Protect:** Restrict log access, forward to protected centralized storage, rotate and retain logs, monitor collection failures, and avoid logging passwords or secret tokens.
* **Use:** Correlate repeated failures followed by a successful privileged login; investigate and respond. Recording an event alone does not stop an attack, but monitoring can support rapid response.

#### D. Virtualization Security (NIST SP 800-125)
* **Hypervisor Architecture:**
  * **Type 1 (Bare-Metal):** Runs directly on hardware (VMware ESXi, Microsoft Hyper-V, KVM); smaller attack surface, higher performance.
  * **Type 2 (Hosted):** Runs on top of a host OS (VirtualBox, VMware Workstation); larger attack surface dependent on host OS integrity.
* **Key Security Vulnerabilities:**
  * **VM Escape:** An attacker breaches guest OS isolation and executes code directly on the host hypervisor, compromising all co-located virtual machines.
  * **Virtual Network Segmentation:** Inter-VM traffic passing across internal virtual switches bypasses physical network firewalls unless dedicated virtual firewalls/microsegmentation are enforced.

---

### Module IV: Database Security & Malware (Ch. 5 & 6)

#### A. Database Security & Inference Attacks

**DBMS architecture and relational elements (explicit PDF sample topics):**
* **Database vs. DBMS:** The database is the organized data; the DBMS is the software that defines, queries, updates, and controls access to it.
* **Typical request path:** User/application -> authenticated DBMS connection -> SQL parser/query processor and optimizer -> storage/transaction manager -> tables, indexes, and logs. Authorization checks govern permitted operations.
* **Metadata/catalog:** Describes schemas, tables, columns, constraints, and privileges. Protect it because it exposes database structure.
* **Relation/table:** Rows are tuples/records; columns are attributes with defined domains/data types. A schema defines structure and constraints; the current rows are its instance.
* **Keys:** A candidate key uniquely identifies a row; the primary key is the selected candidate key. A foreign key references a candidate/primary key in another or the same table, enforcing referential integrity.
* **Example:** `Patron(patron_id PK, name)` and `Loan(loan_id PK, patron_id FK, book_id, due_date)`. The foreign key prevents loans referring to nonexistent patrons; it does not determine which employee may read patron records.
* **SQL categories:** DDL defines schema (`CREATE`, `ALTER`); DML queries/changes data (`SELECT`, `INSERT`, `UPDATE`, `DELETE`); `GRANT`/`REVOKE` control privileges.
* **Access control:** Give application accounts and users only needed privileges; group permissions through roles. Views can restrict exposed rows/columns, but underlying privileges must also be configured correctly.
* **Encryption:** Protect stored data/backups and network connections; manage keys separately. Encryption at rest does not prevent an authorized application account from retrieving data through SQL injection.
* **Inference Attacks:** Deriving sensitive confidential data by issuing sequences of non-sensitive aggregate queries (e.g., tracking average salary changes as specific employees join or depart).
* **Defenses:** Query perturbation, cell suppression, differential privacy, strict Role-Based Access Control (RBAC).

#### B. Malware Classifications & Propagation
* **Viruses:** Attaches itself to legitimate executable files; requires human user intervention/execution to propagate.
  * *Parasitic (File), Boot-Sector, Macro, Polymorphic (mutates decryptor routine), Metamorphic (rewrites whole code).*
* **Worms:** Standalone malicious programs that propagate autonomously across networks by exploiting service vulnerabilities without user action (e.g., Morris Worm, Blaster).
* **Trojans:** Misleads users of its true intent by appearing legitimate; carries covert malicious payloads.
* **Rootkits:** Stealth software designed to maintain administrative access while hiding its presence (modifies kernel data structures, process lists, and API hooks).
* **Ransomware:** Denies access to data/systems, commonly through encryption, and demands payment; data theft may add extortion pressure.
* **Spyware / keyloggers:** Covertly collect activity or credentials.
* **Logic bombs:** Trigger malicious behavior when a condition/time is reached.
* **Downloaders / droppers:** Retrieve or install additional malware.
* **APT:** A persistent, targeted adversary campaign that can use multiple malware types; not a single propagation mechanism.
* **Botnets:** Network of compromised zombie machines controlled by a Bot Herder via Command and Control (C2) channels (IRC, HTTP, P2P) used for DDoS, spam, and credential stuffing.

---

### Module V: Network Security and Firewalls (Ch. 9 & Week 14 Slides)

#### A. Network Security Fundamentals, Building Blocks & Standards (Week 14 `Network Security.pdf`)
* **Definition & Benefits:** Technologies, policies, people, and procedures protecting communication infrastructure from cyberattacks, unauthorized access, and data loss while upholding the **CIA triad**. Core benefits: **Data Protection**, **System Resilience & Compliance**, and **Trust & Access Control**.
* **Three Network Security Building Blocks (Lecture Slide 4):**
  1. **Cryptography**
  2. **Security Policies**
  3. **Secure Design**
* **Protected Network Resources (Tangible vs. Non-Tangible):**
  * **Tangible (Hardware):** End-user devices (laptops, desktops, phones, peripherals) and network infrastructure (servers, routers, switches, firewalls).
  * **Non-Tangible (Software & Data):** System software & apps (OS, applications, source code), Data & IP (databases, cloud storage, intellectual property), and confidential files (financial records, sensitive documents, archived media).
* **Four Forms of Protection:** Access Control, Authentication, Encryption, Digital Signatures.
* **Security Standards Taxonomy:**
  * *By Organization Scope:* **International** (`IEEE`, `ISO`, `ITU`, `IETF`), **Multinational** (`CEN`, `ETSI`), **National Government** (`NIST`, `ANSI`).
  * *By Service/Industry:* Public Key Cryptography & S/MIME, **FIPS** (Federal Information Processing Standards for federal cryptographic modules), **SSL/TLS**.
  * *By Size/Implementation:* Physical security, Operating systems, System logs, Data security.
* **Sources of Threats vs. Network Vulnerabilities:**
  * *5 Threat Sources:* Weaknesses in network infrastructure/communication protocols; hacker & malware; insider threat & social engineering; physical theft; vulnerabilities in OS protocols.
  * *5 Vulnerability Sources:* Design flaws; human factors; software complexity; poor security management; incorrect implementation.
* **Tools & Techniques (Slide 10):** Firewall, Intrusion Prevention Systems (IPS), Remote Access VPNs, Web and DNS Filtering, Network Access Control (NAC), Attack Surface Management, Antivirus & Sandboxing.

#### B. Firewall Types and Decisions
| Type | Decision basis | Strength / limitation |
|---|---|---|
| Packet filtering firewall (Stateless) | Each packet's IPs, ports, protocol, direction, and flags against ACLs (`Rule \| Direction \| Src \| Dest \| Protocol \| Dest port \| Action`) | **Advantages:** simple, transparent to users, very high speed. **Weaknesses:** no upper-layer inspection, limited logging, no advanced user authentication, prone to misconfiguration |
| Stateful inspection | Header rules plus a connection-state table (session context) | Recognizes expected return traffic; allowed connections can still carry attacks |
| Application-level gateway / proxy | Terminates connections and applies application-specific rules | Fine-grained protocol inspection; more processing and protocol-specific configuration |
| Circuit-level gateway | Monitors TCP handshakes and validates/relays sessions or circuits (e.g., SOCKS) | Controls session establishment without inspecting application content deeply |
| Host-based / Personal firewall | Software on an individual endpoint controlling that device's traffic | Protects single end-user devices / enforces local policy |
| Network device firewall | Built into routers and switches | Filters traffic at the network perimeter |
| Virtual firewall | Software-based firewall in virtualized/cloud infrastructure | Protects virtual machines and cloud environments |

* **Firewall Access Policy Criteria (NIST SP 800-41):** Filters traffic based on (1) IP Address & Protocol Values, (2) Application Protocol, (3) User Identity, and (4) Network Activity.

#### C. Three Firewall Design Goals
1. All traffic crossing the protected boundary passes through the firewall.
2. Only traffic permitted by the security policy passes.
3. The firewall itself resists penetration through hardening and minimal trusted services. This is a design goal, not a guarantee of invulnerability.

#### D. Architectural Network Security Controls & Limits
* **Boundary router / screening router:** Applies routing and packet-filtering policy at a network edge.
* **Bastion host:** A deliberately hardened exposed host, often running a gateway/proxy service.
* **DMZ / screened subnet:** Separates public services from the internal network. Permit only necessary flows, such as Internet -> HTTPS web server and web server -> specific backend service; block direct Internet -> internal database access.
* **Segmentation and internal firewalls:** Separate trust zones to limit lateral movement; a perimeter firewall alone does not control every internal flow.
* **VPN / IPsec / TLS:** Protect traffic confidentiality/integrity and authenticate peers as configured; encryption does not establish that an endpoint or payload is harmless.
* **IDS/IPS and centralized monitoring:** Detect suspicious activity, correlate alerts, and support response alongside firewall policy.
* **Rule design:** Use least privilege, explicit inbound/outbound policies, a default-deny baseline, logging, and regular rule review. Rule ordering matters in first-match systems.
* **Limits (Slide 11 & Ch. 9):** Firewalls cannot protect against attacks that bypass the firewall, may not protect fully against internal/insider threats, may be bypassed via an **improperly secured wireless LAN** accessible from outside, and may lack visibility into encrypted application data without appropriate inspection.

---

## 4. Key Distinctions & High-Yield Comparison Tables

### Table 1: Detection Approaches & Systems
| Attribute | Signature-Based IDS | Anomaly-Based IDS | In-Line IPS |
|---|---|---|---|
| **Underlying Logic** | Known attack patterns / rules | Deviation from baseline behavior | Active traffic inspection & blocking |
| **Zero-Day Efficacy** | Limited to matching known patterns | **High (Capable of detection)** | Dependent on signature/anomaly engine |
| **False Alarm Rate** | Very Low | High | Medium-High (Risk of blocking valid traffic) |
| **Deployment Mode** | Passive (SPAN/Tap) | Passive (SPAN/Tap) | Active (In-line transit) |

### Table 2: Memory Exploit Defenses
| Defense Mechanism | Layer of Defense | How It Operates | Bypassing Vector |
|---|---|---|---|
| **Stack Canary** | Compiler / Runtime | Injects check value before return address | Canary leakage / brute force |
| **DEP / NX Bit** | CPU / OS Kernel | Marks selected pages non-executable | Return-Oriented Programming (ROP) |
| **ASLR** | OS Loader | Randomizes stack, heap, library offsets | Information leak of pointers |

---

## 5. Active Recall Question Bank & Practical Scenarios

### 5.1 Final Exam Practice Questions & Solutions (Direct from 430_Prac_Qs)

> [!NOTE]
> The following 10 practice questions directly match the official Final Exam Practice Questions (`430_Prac_Qs.pdf`; security questions despite the filename; solutions below are study answers, not an instructor answer key). Question stems and answer choices follow that practice PDF, with formatting normalized. Answers and explanations are study solutions, not an official instructor answer key.

#### Question 1 (Multiple Choice)
**Which Windows feature provides full-disk encryption using AES?**  
- A. Windows Defender  
- B. NTFS permissions  
- C. BitLocker  
- D. Encrypting File System (EFS)  

* **Correct Answer:** **C. BitLocker**
* **Technical Explanation & Rationale:**
  * **BitLocker** is Windows' native volume/full-disk encryption feature designed to protect data at rest by encrypting entire system volumes and data drives using the AES cipher (AES-128 or AES-256 in XTS or CBC mode). It leverages the Trusted Platform Module (TPM) chip to ensure platform boot integrity.
  * **Why other options are incorrect:**
    * *A. Windows Defender:* An endpoint antivirus and anti-malware suite; it does not encrypt disk volumes.
    * *B. NTFS permissions:* Discretionary access control lists (DACLs) governing user/group read/write access at the file system level; does not encrypt disk sectors.
    * *D. Encrypting File System (EFS):* Provides file- and folder-level encryption tied to individual user certificates on NTFS volumes, not full-disk/volume encryption.

---

#### Question 2 (Open Response)
**What is the difference between active and passive sensors used by an IDS?**  

* **Comprehensive Model Answer:**
  * **Passive Sensors:**
    * **Placement & Data Flow:** Deployed **out-of-band** (via a network TAP or switch SPAN/mirror port). Traffic does **not** pass through the sensor itself; instead, the sensor receives and monitors a cloned copy of network traffic.
    * **Impact on Traffic & Latency:** Adds **zero latency** or delay to live network throughput. If the passive sensor fails or crashes, legitimate network traffic continues uninterrupted (fail-safe).
    * **Response Capability:** Cannot directly drop, reject, or block in-flight malicious packets before they reach their destination. Responses are limited to post-detection actions, such as sending out-of-band TCP RST (Reset) packets or signaling external firewalls to block the offending IP address.
  * **Active (Inline) Sensors:**
    * **Placement & Data Flow:** Deployed **in-line** directly in the physical traffic stream (operating as an Intrusion Prevention System - IPS). All incoming and outgoing network packets pass physically or logically **through** the sensor.
    * **Impact on Traffic & Latency:** Can introduce measurable processing latency as every packet must be evaluated before forwarding. Furthermore, an inline device represents a potential single point of failure (requiring a hardware fail-open bypass switch).
    * **Response Capability:** Possesses immediate, proactive mitigation capabilities: it can drop malicious packets on the fly (`drop` rule in Snort), terminate TCP sessions, strip malicious payloads, or rate-limit traffic in real time before malicious data touches target hosts.

---

#### Question 3 (Multiple Choice)
**A passive network sensor differs from an inline sensor because it:**  
- A. Can only monitor wireless network traffic  
- B. Monitors only a copy of network traffic without the actual traffic passing through it  
- C. Can actively block malicious packets before they reach their destination  
- D. Is inserted directly into the network segment so all traffic passes through it  

* **Correct Answer:** **B. Monitors only a copy of network traffic without the actual traffic passing through it**
* **Technical Explanation & Rationale:**
  * By definition, a passive sensor connects to a SPAN/mirror port or network TAP, receiving a duplicated stream of packets. Option D defines an inline sensor. Option C defines an active/inline IPS capability. Option A is factually false (passive sensors monitor both wired and wireless Ethernet).

---

#### Question 4 (Multiple Choice)
**_______________ form of attack injects code in one or more conditional statements so they always evaluate to true.**  
- A. Piggybacked queries  
- B. End-of-line comment  
- C. Cross-site scripting  
- D. Tautology  

* **Correct Answer:** **D. Tautology**
* **Technical Explanation & Rationale:**
  * In SQL Injection (SQLi), a **tautology attack** injects boolean expressions into SQL query `WHERE` clauses that are mathematically or logically always true (such as `' OR '1'='1` or `' OR 1=1 --`). This forces the database engine to return all rows (e.g., dumping user accounts or bypassing authentication gates like `SELECT * FROM Users WHERE user = '' OR '1'='1'`).
  * **Distinctions:**
    * *Piggybacked queries:* Use delimiter characters (`;` in MSSQL/PostgreSQL) to append entirely separate SQL statements (e.g., `; DROP TABLE Users;`).
    * *End-of-line comments:* Inject SQL comment characters (`--` or `/*`) to nullify the remainder of legitimate backend query logic.
    * *Cross-site scripting (XSS):* Targets client-side web browsers by executing injected JavaScript, rather than manipulating backend SQL queries.

---

#### Question 5 (Multiple Choice)
**What is one of the three design goals of a firewall?**  
- A. To eliminate all internal threats  
- B. To reduce hardware costs  
- C. To increase network speed  
- D. To be immune to penetration  

* **Correct Answer:** **D. To be immune to penetration**
* **Technical Explanation & Rationale:**
  * Per William Stallings (*Computer Security: Principles and Practice*, Ch. 9), a network firewall must satisfy **three foundational design goals**:
    1. **Single Choke Point (All traffic passes through):** All traffic from inside to outside, and vice versa, must pass through the firewall (no bypass links, unauthorized modems, or alternate egress paths).
    2. **Authorized Traffic Only:** Only authorized traffic, as strictly defined by local organizational security policy, will be permitted to pass through.
    3. **Immunity to Penetration:** The firewall system itself must be immune to penetration, which implies using a hardened system, running minimal trusted operating software, and patching all vulnerabilities.
  * *Note:* Firewalls cannot eliminate internal insider threats (Option A) and generally add latency rather than increasing speed (Option C).

---

#### Question 6 (Multiple Choice)
**In Role Based Access Control (RBAC) for databases, which Microsoft SQL Server role category allows administrators to define custom permission groupings tailored to their specific application needs?**  
- A. Application owner roles  
- B. Fixed server roles  
- C. User defined roles  
- D. Fixed database roles  

* **Correct Answer:** **C. User defined roles**
* **Technical Explanation & Rationale:**
  * Microsoft SQL Server categorizes roles into:
    * **Fixed Server Roles:** Built-in server-wide roles with rigid, non-modifiable permissions (e.g., `sysadmin`, `serveradmin`, `securityadmin`, `diskadmin`).
    * **Fixed Database Roles:** Built-in database-level roles with rigid, predefined scopes (e.g., `db_owner`, `db_datareader`, `db_datawriter`, `db_denydatawriter`).
    * **User-Defined Roles (Database & Server Roles):** Created by DBAs using `CREATE ROLE [RoleName]` to bundle granular permissions tailored to custom application roles (e.g., `BillingAnalyst`, `NursePractitioner`) in accordance with the principle of least privilege.

---

#### Question 7 (Multiple Choice)
**A packet filtering firewall makes its forwarding or discarding decision primarily based on:**  
- A. The content of the application layer payload and user identity  
- B. The state of active TCP sessions and connection history  
- C. ACL rules applied to IP header information for each incoming and outgoing packet  
- D. TCP handshake verification without inspecting packet content  

* **Correct Answer:** **C. ACL rules applied to IP header information for each incoming and outgoing packet**
* **Technical Explanation & Rationale:**
  * A traditional **stateless packet filter** inspects each network packet in total isolation against access control list (ACL) rules based strictly on Layer 3 (IP) and Layer 4 (TCP/UDP) header fields: Source IP address, Destination IP address, Source Port, Destination Port, IP Protocol (TCP/UDP/ICMP), and TCP header flags (SYN/ACK).
  * **Contrast:** Option B describes a *stateful inspection firewall* (which maintains an internal connection state table). Option A describes an *application-level gateway (proxy)* or Next-Gen Firewall (NGFW).

---

#### Question 8 (Applied Scenario — Threat Modeling)
**Scenario:**  
*A city library is designing a new digital system where patrons can search the catalog, place holds on books, renew borrowed items, and pay fines online. The system will be accessible from any internet connected device.*  
**Apply threat modeling to this system by answering all four core questions:**  
1. *What are we building? (Describe the system and its components)*  
2. *What can go wrong? (Identify at least three potential security threats)*  
3. *What are we going to do about it? (For each threat you identified, propose one countermeasure)*  
4. *Did we do a good job? (Explain one way you would validate that your threat analysis is complete)*  

* **Comprehensive Model Answer:**

##### 1. What are we building? (System Architecture & Components)
The library system is a public-facing, multi-tier web application architecture comprising:
1. **Client / Front-End Tier:** Responsive web interface accessible from patron web browsers and mobile devices over public Internet via HTTPS.
2. **DMZ / Web & Application Server Tier:** Reverse proxy / Web server (Nginx/Apache) handling SSL termination and REST API application services (catalog search indexing, book reservation queue, renewal logic, and fine calculation engine).
3. **Internal Database Tier:** Relational database management system (e.g., PostgreSQL/SQL Server) storing patron PII (names, addresses, library card IDs, hashed passwords/PINs), checkout histories, book catalog metadata, and fine records.
4. **External Payment Gateway Integration:** Secure API connection to a PCI-DSS certified payment processor (e.g., Stripe) to handle cardholder payment data off-premises.

##### 2. What can go wrong? (Threat Identification using STRIDE)
* **Threat 1: SQL Injection / Information Disclosure (STRIDE: Information Disclosure & Tampering):**  
  Attackers inject malicious SQL statements into user input fields (e.g., catalog search bar or login form) to execute tautology or UNION queries, dumping confidential patron records, loan histories, and authentication credentials.
* **Threat 2: Fine Payment Tampering / Parameter Manipulation (STRIDE: Tampering):**  
  An attacker manipulates HTTP POST parameters (e.g., changing `fine_amount=50.00` to `fine_amount=0.01` or spoofing a successful payment webhook) to clear library fines without valid payment.
* **Threat 3: Denial of Service (DoS) / Resource Exhaustion (STRIDE: Denial of Service):**  
  Malicious actors or scraping bots flood catalog search endpoints or book hold reservation APIs with high-volume automated requests, consuming database connection pools and CPU, causing service outages for legitimate patrons.
* **Threat 4: Credential Stuffing & Account Takeover (STRIDE: Spoofing):**  
  Attackers use automated credential stuffing against library card numbers/PINs to hijack patron accounts, tamper with reservations, or access reading history.

##### 3. What are we going to do about it? (Mitigations & Countermeasures)
* **Countermeasure for Threat 1 (SQLi):** Enforce **parameterized queries / prepared statements** across all database interactions, disallow dynamic SQL concatenation, and configure database RBAC with least privilege so the web application account cannot access administrative schema tables.
* **Countermeasure for Threat 2 (Payment Tampering):** Never trust client-submitted monetary values. Calculate all fine totals strictly server-side, offload card collection to third-party hosted tokenized iframes (PCI-DSS compliant), and cryptographically verify payment gateway webhook signatures using HMAC-SHA256.
* **Countermeasure for Threat 3 (DoS):** Deploy an edge Web Application Firewall (WAF) and enforce **rate-limiting / token-bucket algorithms** on search and transactional endpoints (e.g., max 30 requests/minute per IP). Implement CAPTCHA on checkout/hold actions after repeated queries.
* **Countermeasure for Threat 4 (Account Takeover):** Implement progressive account lockout thresholds after repeated failed PIN attempts, enforce HTTPS/TLS 1.3 throughout with secure HTTP-only cookies, and implement multi-factor authentication (MFA) for staff accounts.

##### 4. Did we do a good job? (Validation & Verification)
* **Validation Methodology:** Conduct a structured **Threat Model Review and Penetration Test**:
  1. Map all components and data flows against the **STRIDE matrix** to ensure zero unmitigated threat categories remain.
  2. Perform automated dynamic application security testing (DAST using OWASP ZAP or Nessus) and manual penetration testing simulating malicious patron actions (verifying SQL injection resilience, parameter manipulation rejection, and rate-limiting enforcement).
  3. Perform continuous code review and automated CI/CD static security analysis (SAST) prior to deploying changes to production.

---

#### Question 9 (Multiple Choice)
**Honeypots serve all of the following core functions EXCEPT:**  
- A. Keeping the attacker engaged long enough for administrators to respond  
- B. Collecting information about attacker activity  
- C. Diverting attackers away from critical systems  
- D. Automatically patching vulnerabilities discovered during an attack  

* **Correct Answer:** **D. Automatically patching vulnerabilities discovered during an attack**
* **Technical Explanation & Rationale:**
  * Honeypots are decoy systems designed to deceive attackers and capture threat intelligence. Their core functions are:
    1. **Diverting** attackers away from critical live enterprise systems.
    2. **Delaying / Engaging** attackers to buy time for security response teams to analyze the incident and mount defenses.
    3. **Collecting Intelligence** on adversary tools, tactics, malware binaries, and zero-day attack patterns (high-fidelity data since legitimate traffic should never touch a honeypot).
  * Honeypots **do not** automatically patch production software or vulnerabilities. Vulnerability patching requires distinct configuration management and testing workflows.

---

#### Question 10 (Multiple Choice)
**What is the final step in the process of initially securing the base operating system?**  
- A. Configuring resource controls  
- B. Application configuration  
- C. Installing additional security controls  
- D. Security testing  

* **Correct Answer:** **D. Security testing**
* **Technical Explanation & Rationale:**
  * Under NIST SP 800-123 and standard OS hardening frameworks, the hardening process follows a structured sequence:
    1. *Planning & Preparation:* Assess operational needs and threat environment.
    2. *Minimal Installation:* Install minimal OS footprint from verified, secure media.
    3. *Initial Patching:* Apply patches in an isolated staging network.
    4. *Service & Port Minimization:* Disable/uninstall unnecessary services, daemons, and protocols.
    5. *User & Authentication Configuration:* Remove default accounts, configure password/MFA rules, enforce least privilege.
    6. *Resource Controls & File System Hardening:* Configure file system permissions (DAC/MAC), SUID/SGID auditing, chroot/namespaces.
    7. *Additional Security Controls:* Install endpoint protection, local firewall, and host-based IDS/FIM (e.g., Tripwire).
    8. **Security Testing (Final Step):** Run vulnerability scans (e.g., Nessus, OpenVAS, MBSA) and configuration compliance audits to test and verify that hardening goals were met before exposing the machine to production.

---

### 5.2 High-Yield Companion Practice Questions & Technical Drill

1. **Scenario: Analyzing a Snort Rule**  
   * **Rule:** `drop tcp any any -> 192.168.1.100 22 (msg:"SSH Brute Force Attempt"; flags:S; threshold:type both, track by_src, count 5, seconds 60; sid:2000005; rev:1;)`  
   * **Question:** What does this rule do?  
   * **Answer:** It operates in IPS mode (`drop`), inspecting TCP traffic from any source IP/port destined for internal server `192.168.1.100` on port 22 (SSH). It matches TCP SYN packets to that SSH port. In Snort 2, `threshold:type both` controls alert frequency (at the threshold, at most once per interval), rather than delaying the drop action until five attempts. In inline mode, matching packets are dropped independently of alert thresholding. SYN counts alone do not prove failed SSH authentication; this rule may also block legitimate SSH connections. Follow the Snort version used in the lab.

2. **Q: How does a Low-Interaction Honeypot differ from a High-Interaction Honeypot in implementation and risk?**  
   * **A:**
     * *Low-Interaction Honeypot (e.g., Honeyd):* Emulates only specific services/daemons (e.g., fake SSH or HTTP banners). It collects preliminary scanning and brute-force intelligence with minimal resource consumption and **lower risk**, but not zero risk, of being leveraged to launch attacks against third parties, but cannot capture complex multi-stage exploits.
     * *High-Interaction Honeypot (e.g., physical or full VM):* Runs a real operating system and real applications. It allows full attacker interaction, capturing novel rootkits and zero-day attacks, but carries **high operational risk** because if the attacker achieves kernel compromise or VM escape, the honeypot can be weaponized as an attack launchpad unless strictly contained via honeynet firewalls.

3. **Q: Why does installing an application and later uninstalling it fail to satisfy the NIST SP 800-123 minimal installation principle?**  
   * **A:** Uninstall routines frequently leave behind registry modifications, shared dynamic link libraries (`.dll`), helper services, default temporary accounts, and open firewall rules, permanently increasing the host's attack surface.

4. **Q: Compare SQL Injection attack types: Tautology vs. UNION-based vs. Blind SQL Injection.**  
   * **A:**
     * *Tautology:* Injects boolean logic (e.g., `' OR '1'='1`) to make conditional statements unconditionally true, bypassing authentication or returning all records.
     * *UNION-based:* Appends the result set of an attacker-crafted query to the original query results using the `UNION` operator to extract data from arbitrary database tables directly into the web application response.
     * *Blind SQLi:* Used when application error messages and data returns are suppressed. The attacker extracts data bit-by-bit by observing boolean responses (e.g., page renders differently) or time delays (e.g., `WAITFOR DELAY '0:0:5'`).

5. **Q: Explain how a Chroot Jail confines a potentially compromised web server.**  
   * **A:** It resets the root directory (`/`) for that process to a sandboxed directory path (e.g., `/var/www/jail`). Absolute pathname lookup starts at the new root. This reduces filesystem exposure, but chroot alone does not guarantee containment, especially for privileged processes or processes retaining access outside the tree.

6. **Q: What is the critical vulnerability introduced by setting the SUID bit on a binary owned by root?**  
   * **A:** The binary executes with root privileges regardless of which unprivileged user runs it. If the program contains a flaw (such as an unchecked buffer overflow, path injection, or shell escape), an attacker can hijack control flow to spawn an interactive shell with root privileges.

7. **Q: What additional inspection can an Application-Level Gateway (Proxy) provide compared with a Stateful Packet Inspection firewall, and what is its trade-off?**  
   * **A:** An application gateway terminates connections at both sides (acting as a true intermediary), reassembles packets, and inspects the complete application-layer payload (parsing HTTP headers, SQL commands, etc.) while blocking direct end-to-end IP connections. The trade-off is significantly higher processing overhead, reduced throughput/higher latency, and the requirement for separate custom proxy software for each supported application protocol.

---

## 6. High-Density Cheat Sheet Summary
* **Snort Rule Structure:** `Action Protocol Src_IP Src_Port -> Dst_IP Dst_Port (Options;)`
* **Snort Custom Rule SID Range:** $\ge 1,000,000$.
* **Linux Permissions:** $r=4, w=2, x=1$. Special bits: SUID = $4000$, SGID = $2000$, Sticky = $1000$.
* **Buffer Overflow Defense Triad:** ASLR (Random addresses) + DEP/NX (Non-executable stack) + Canaries (Integrity check cookies).
* **SQLi Primary Defense:** Parameterized queries / Prepared statements.
* **Malware Differentiator:** Viruses require host execution; Worms replicate autonomously over network sockets.
* **OS Hardening Core (NIST SP 800-123):** Plan $\rightarrow$ Minimal install $\rightarrow$ Patch on isolated net $\rightarrow$ Least privilege $\rightarrow$ Disable unused services/ports $\rightarrow$ FIM (Tripwire).
* **Virtualization (NIST SP 800-125):** Type 1 runs directly on hardware; Type 2 depends on a host OS. Security depends on configuration, patching, and isolation; watch for VM escape.
* **Network Security (Week 14 / NIST SP 800-41):** 3 Building Blocks = Cryptography, Security Policies, Secure Design; 4 Forms of Protection = Access Control, Authentication, Encryption, Digital Signatures; Firewall policy filters on IP/Protocol, App Protocol, User Identity, Network Activity.


## 7. Final Self-Check and Source Notes

Before the exam, be able to explain without notes:
1. A DBMS request path; table/row/column, primary/foreign key, roles, and SQL injection defenses.
2. How viruses, worms, trojans, rootkits, bots, and ransomware differ; how labels can overlap.
3. IDS components, signature/anomaly/protocol analysis, false positives/negatives, passive vs. inline deployment, Snort headers/options, and honeypot risks.
4. Buffer overflow mechanics and defenses; input validation, output encoding, SQLi, XSS, CSRF, and software testing, alongside the rest of Ch. 11.
5. OS hardening order, Linux permissions, Windows controls, virtualization threats, and useful protected audit logs.
6. Firewall types, the three design goals, and a segmented network/DMZ diagram with permitted flows.

**Scope authority:** `CIS 457 Final Exam Study Guide.pdf`, page 4 (Prof. Folu Olajide). The explanations and drills expand its sample topics; they are not predictions of exact exam questions. Cryptography review and added software attack examples remain supporting study material rather than separately confirmed exam topics.

**Technical clarification references:**
* [NIST SP 800-94: IDPS components and detection approaches](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-94.pdf).
* [Snort rule actions](https://docs.snort.org/rules/headers/actions) and [Snort thresholding](https://www.snort.org/faq/readme-thresholding). Syntax and behavior depend on the lab's Snort version.
* [Linux chroot manual: isolation limitations](https://www.man7.org/linux/man-pages/man2/chroot.2.html).

**Revision:** November 27, 2026. Added explicit PDF coverage mapping; expanded databases, IDS components, malware, logging, and network/firewall architecture; corrected Snort pass/threshold behavior, stack-growth wording, chroot guarantees, and several absolute security claims.
**Revision (Dec 1, 2026):** Integrated Prof. Olajide's `Week 14/Network Security.pdf` slides into Module V and Section 6 (3 Network Security Building Blocks, tangible vs. non-tangible resources, 4 forms of protection, standards taxonomy, threat vs. vulnerability sources, NIST SP 800-41 firewall policy criteria, packet-filtering pros/cons, network device & virtual firewalls, and wireless LAN bypass risk).
