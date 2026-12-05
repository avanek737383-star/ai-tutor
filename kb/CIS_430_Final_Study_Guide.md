# CIS 430: Computer & Cyber Forensics — Final Exam Study Guide
**Course:** CIS 430 – 01: Computer and Cyber Forensics (Fall 2026)  
**Instructor:** Prof. Syed Ali Qasim (`qasims@gvsu.edu`)  
**Target Output Directory:** `00. Fall 2026 Class Stuf/_FINALS`  
**Primary Source Material:** *Guide to Computer Forensics and Investigations* (6th Edition) — Bill Nelson, Amelia Phillips, Christopher Steuart; Course Lecture Slides (Lectures 07–12); In-Class Raw Notes & Transcripts; Lab Assignments & Practical Case Exercises.

---

## 1. Exam Structure, Logistics & Coverage Blueprint

* **Syllabus Policy:** Per the official course syllabus, Exam 2 serves as the Final Exam. The syllabus notes: *"Each exam covers the materials presented during the corresponding time period. There will be no comprehensive/accumulative final exam."*
* **Core Focal Scope (Post-Midterm Modules):**
  1. **Module 7:** Linux and Macintosh File Systems & Artifact Forensics (Ch. 7 & Lecture 07)
  2. **Module 8:** Graphic / Image File Forensics & Steganography (Ch. 8 & Lecture 08)
  3. **Module 9:** Analysis, Validation, and Data-Hiding Techniques (Ch. 9 & Lecture 09)
  4. **Module 10 & 11:** Email & Social Media Forensics (Ch. 11, Lectures 10/11 & Raw Class Notes)
  5. **Module 12:** Mobile Device Forensics & Acquisition (Ch. 12 & Mobile Modules)
* **Essential Foundational Review Bridge:** While the focus is post-midterm, fundamental digital forensics concepts (chain of custody, search authority/Fourth Amendment limits, bit-stream imaging integrity, cryptographic hash verification, order of volatility) underpin all forensic validation questions.

---

## 2. Master Final Exam Study Roadmap

```
┌───────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   CIS 430 FINAL EXAM ROADMAP                                      │
├────────────────────────────────┬────────────────────────────────┬─────────────────────────────────┤
│    FILE SYSTEMS & OS ARTIFACTS │      MEDIA & DATA HIDING       │    COMMUNICATIONS & NETWORK     │
├────────────────────────────────┼────────────────────────────────┼─────────────────────────────────┤
│ • Linux: Inodes, Superblocks,  │ • Raster vs Vector formats     │ • Email: MUA, MTA, MDA          │
│   Block Groups, /etc/passwd,   │ • RAW vs JPEG/EXIF metadata    │ • Header tracing (Bottom-to-Top)│
│   /var/log/auth.log, syslogs   │ • Magic Numbers & Signatures   │ • SMTP, POP3, IMAP, SPF, DKIM   │
│ • macOS: HFS+, APFS, B-Trees,  │ • Steganography: LSB insertion │ • Server logs: Sendmail, Postfix│
│   Catalogs, Plist files,       │ • NTFS Alternate Streams (ADS) │ • Social Media subpoenas/warrants│
│   Data vs Resource Forks       │ • Slack Space & Bad Sectors    │ • Mobile: Manual/Logical/Phys   │
│                                │ • HPA / DCO Hidden Partitions  │ • SIM cards, SQLite & Faraday   │
└────────────────────────────────┴────────────────────────────────┴─────────────────────────────────┘
```

---

## 3. Module-by-Module Technical Deep-Dive

### Module 7: Linux and Macintosh File Systems & Artifacts (Ch. 7 / Lecture 07)

#### A. Linux File System Mechanics (Ext2 / Ext3 / Ext4)
* **Structural Architecture:**
  * **Boot Block (MBR/VBR):** Contains code to bootstrap the operating system; located at the very start of the partition.
  * **Superblock:** Contains global file system geometry and metadata (block size, total blocks, inode count, free block/inode counters, mount count, file system state). A corrupt superblock renders the partition unmountable; backup copies are distributed across block groups (e.g., at group 0, 1, and powers of 3, 5, 7 in sparse superblock setups).
  * **Group Descriptors:** Describe block bitmap, inode bitmap, and inode table locations for each block group.
  * **Block Bitmap:** Bit array tracking allocation status (0 = free, 1 = allocated) for data blocks in the group.
  * **Inode Bitmap:** Bit array tracking allocation status of inodes.
  * **Inode Table:** Contiguous array of inode structures.
* **The Inode Structure (Critical Technical Concept):**
  * An inode contains **all metadata** about a file **except its filename and actual data contents**.
  * Contains: File type, permissions (`rwxrwxrwx`), owner UID, group GID, file size, link count, and timestamps:
    * `atime` (access time), `mtime` (content modification time), `ctime` (inode status change time), and `crtime`/`btime` (creation/birth time in Ext4).
  * **Direct vs. Indirect Pointers (Ext2/Ext3 addressing):**
    * Standard Ext2/Ext3 inode contains 15 pointers:
      * **12 Direct Pointers:** Point directly to data blocks.
      * **1 Indirect Pointer:** Points to a block containing pointers to data blocks.
      * **1 Double Indirect Pointer:** Points to an indirect block of pointers.
      * **1 Triple Indirect Pointer:** Points to a double indirect block.
    * **Ext4 Extents:** Replaces block pointers with extents (`extent tree`) representing contiguous blocks (up to 128 MB per extent), speeding up large file access and reducing fragmentation.
* **Hard Links vs. Soft (Symbolic) Links:**
  * **Hard Link:** A directory entry pointing directly to an existing inode number on the **same file system**. Shares the exact same inode. Deleting the original name only decrements the inode link count; data persists until link count drops to zero and the file is closed.
  * **Soft Link (Symlink):** A separate file with its **own unique inode** whose data content is merely a pathname string pointing to the target. Can span across different file systems. If target is deleted, symlink is broken ("dangling").
* **Key Linux Log Files & Investigation Paths:**
  * `/var/log/auth.log` (Debian/Ubuntu) or `/var/log/secure` (RHEL/CentOS): User authentication, SSH logins, `sudo` usage.
  * `/var/log/syslog` or `/var/log/messages`: System activity, service daemons, kernel events.
  * `/etc/passwd`: User account definitions (UID, GID, home directory, shell; modern systems place password hashes in `/etc/shadow`).
  * `/etc/shadow`: Salted password hashes, account expiration, password aging.

#### B. Macintosh Forensics (HFS+ and APFS)
* **HFS+ Architecture:**
  * Uses **B-Trees** (balanced trees) for fast index searching.
  * **Catalog File:** B-Tree maintaining hierarchy of all files and folders.
  * **Extents Overflow File:** Records allocation blocks allocated to files when initial contiguous extent runs out.
  * **Forks:** Files traditionally had two forks:
    * **Data Fork:** Raw user data.
    * **Resource Fork:** Icons, menus, application resources, and metadata.
* **APFS (Apple File System):**
  * Modern default for macOS, iOS, iPadOS.
  * Uses **Copy-on-Write (CoW)** architecture (modifications write to new blocks before updating references, preserving old state).
  * Features: Space Sharing (multiple volumes share a free pool), Snapshots (point-in-time read-only instances), Strong Encryption (single-key or multi-key).
* **Mac Artifacts:**
  * **Property Lists (`.plist`):** XML or binary formats storing application and OS preferences (`/Library/Preferences`, `~/Library/Preferences`).
  * **fseventsd:** File system event daemon logging file creations, modifications, and deletions.
  * **Unified Logs:** High-volume logging framework examined using the `log show` command.

---

### Module 8: Graphic & Image Forensics & Steganography (Ch. 8 / Lecture 08)

#### A. Graphics Formats & File Internals
* **Raster (Bitmap) vs. Vector Images:**
  * **Raster (Bitmap):** Pixel grid with specific color depths (e.g., BMP, JPEG, PNG, GIF, TIFF). Scaled up = pixelation.
  * **Vector:** Mathematical geometric primitives (lines, curves, polygons; e.g., SVG, AI, EPS). Scales infinitely without loss of resolution.
* **RAW Image Files:**
  * Direct, uncompressed, unrefined sensor dump from digital cameras ("digital negative").
  * Sensor data has not undergone debayering, white-balance, or compression algorithms.
  * Contains rich camera-specific metadata, but larger file size and proprietary formats (e.g., Canon `.CR2`/`.CR3`, Nikon `.NEF`, Sony `.ARW`).
* **JPEG / JFIF Internals & Magic Bytes:**
  * **Header (SOI - Start of Image):** `0xFF 0xD8`
  * **JFIF / EXIF Marker:** `0xFF 0xE0` (JFIF standard) or `0xFF 0xE1` (EXIF header)
  * **Trailer (EOI - End of Image):** `0xFF 0xD9`
  * *Forensic Insight:* Any bytes appearing *after* `0xFF 0xD9` are ignored by standard image viewers, making trailer appending a common hiding place for malicious code or exfiltrated files.

#### B. EXIF Metadata (Exchangeable Image File Format)
* Standard embedded in JPEG and TIFF files containing critical forensic telemetry:
  * Camera make, model, serial number.
  * Shutter speed, aperture, ISO, focal length.
  * Timestamp of capture (local camera time).
  * **GPS Coordinates:** Latitude, Longitude, Altitude (allows pinpointing geographic location).
* *Forensic Caution:* EXIF metadata is easily edited or stripped using tools like ExifTool or social media platforms during upload.

#### C. Compression Techniques
* **Lossless Compression:** No image quality lost; original bit-stream can be reconstructed exactly (e.g., PNG, GIF, BMP, TIFF).
  * Algorithms: Run-Length Encoding (RLE), Lempel-Ziv-Welch (LZW), Huffman Coding.
* **Lossy Compression:** Permanently discards visually redundant frequencies to achieve high compression ratios (e.g., JPEG). Uses Discrete Cosine Transform (DCT) and quantization tables.

#### D. Steganography & Steganalysis
* **Steganography ("Covered Writing"):** Hiding the existence of data within a carrier cover file.
  * **Carrier / Cover File:** The innocuous file (image, audio, video).
  * **Payload / Secret Message:** The hidden text or file.
  * **Stego-Medium:** The resulting file containing the secret.
* **Least Significant Bit (LSB) Insertion:**
  * In 24-bit RGB images (8 bits Red, 8 bits Green, 8 bits Blue per pixel), replacing the last bit (LSB) of each byte changes pixel color values by at most 1/256th (invisible to human eye).
  * To hide 1 byte (8 bits) of secret data, an investigator needs 8 color sample bytes (approx. 2.67 pixels).
* **Steganalysis (Detection):**
  * Statistical analysis (Chi-square test, histogram analysis, sample pair analysis) showing unnatural uniform distributions of LSBs.
  * Comparison against known original hash if available.

---

### Module 9: Analysis, Validation & Data Hiding (Ch. 9 / Lecture 09)

#### A. Scope of Search & Legal Authority
* **Criminal Investigations:** Scope is strictly bounded by the **Search Warrant**. Searching directories, files, or devices outside the warrant's specified scope violates the Fourth Amendment and risks evidence suppression via the Exclusionary Rule.
* **Civil Litigation:** Defined by the **Scope of Discovery** and subpoenas under Federal Rules of Civil Procedure (FRCP). Focuses on relevance to claims/defenses and proportionality.

#### B. Forensic Data Validation & Hashing
* **Cryptographic Hashing:**
  * **MD5:** 128-bit hash (prone to theoretical collisions, but still widely used for fast forensic baseline deduplication).
  * **SHA-1:** 160-bit hash.
  * **SHA-256:** 256-bit hash (industry gold standard for evidence verification).
* **Validation Rule:** The hash of the acquired raw bit-stream image (or E01 image) must match the physical media's original hash prior to examination. Any change in a single bit completely changes the hash (Avalanche Effect).

#### C. Data Hiding Techniques & Countermeasures
1. **File Extension Tampering:** Renaming a file (e.g., changing `confidential.docx` to `image.jpg`).
   * *Countermeasure:* **File Signature Analysis (Magic Numbers).** Compare extension against the file's first several header bytes (e.g., PK zip header `50 4B 03 04` for docx vs `FF D8 FF` for JPEG).
2. **Hiding in Slack Space & Unallocated Space:**
   * **RAM Slack:** Space from end of logical file to end of current sector (historically padded with memory dump; zeroed in modern OS).
   * **File / Drive Slack:** Unused sectors between end of file and end of the cluster allocation unit.
   * *Countermeasure:* Carving and hex analysis across slack space.
3. **Marking Bad Clusters / Sectors:**
   * Attacker marks valid clusters as bad in the FAT table or NTFS cluster bitmap. Operating system bypasses them; data sits intact.
   * *Countermeasure:* Forensic tools read raw physical sectors regardless of file system bad-cluster allocation flags.
4. **Partition Manipulation (HPA & DCO):**
   * **Host Protected Area (HPA):** Area of drive reserved for boot/recovery utilities; hidden from OS via ATA commands (`SET MAX ADDRESS`).
   * **Device Configuration Overlay (DCO):** Allows vendor to configure drive reporting parameters; hidden via ATA commands (`DEVICE CONFIGURATION RESTORE`).
   * *Countermeasure:* Specialized hardware write-blockers and tools (e.g., Tableau, Atola) detect and remove HPA/DCO barriers to image the full physical platter.
5. **NTFS Alternate Data Streams (ADS):**
   * NTFS allows multiple streams attached to a single file entry (`filename.txt:hidden.exe`).
   * Explorer displays only the size and attributes of the primary unnamed stream (`$DATA`).
   * *Countermeasure:* Command line `dir /R` or PowerShell `Get-Item -Stream *`.

---

### Module 10 & 11: Email & Social Media Forensics (Ch. 11 & Recent Notes)

#### A. Email Architecture & Transport Flow
* **Components:**
  * **MUA (Mail User Agent):** The email client (Outlook, Thunderbird, Apple Mail, webmail interface).
  * **MTA (Mail Transfer Agent):** The server routing mail across networks using SMTP (Sendmail, Postfix, Exim, Microsoft Exchange).
  * **MDA (Mail Delivery Agent):** Delivers incoming mail to the user's mailbox storage (Dovecot, Cyrus).
* **Protocols & Standard Ports:**
  * **SMTP (Simple Mail Transfer Protocol):** Port 25 (server-to-server relay), Port 587 (client submission with TLS).
  * **POP3 (Post Office Protocol):** Port 110 (cleartext), Port 995 (POP3S / SSL). Downloads mail locally; typically deletes from server.
  * **IMAP (Internet Message Access Protocol):** Port 143 (cleartext), Port 993 (IMAPS / SSL). Synchronizes folders across devices; retains mail on server.

#### B. Reading & Tracing Email Headers
* **Trace Rule (Crucial Exam Concept):** **Email headers are read from BOTTOM to TOP!**
  * The bottom-most `Received:` line represents the originating client or first hop MTA.
  * Each successive MTA that relays the message prepends a new `Received:` header to the top.
  * The top-most `Received:` line represents the final destination server that received the message.
* **Header Fields:**
  * `Received: from mail.sender.com ([192.0.2.1]) by mail.receiver.com ... for <user@example.com>; Date/Timestamp`
  * `Message-ID:` Unique identifier generated by the first mail server.
  * `Authentication-Results:` Reports validation of SPF, DKIM, and DMARC.
* **Authentication Mechanisms:**
  * **SPF (Sender Policy Framework):** DNS TXT record listing authorized sending IP addresses for a domain.
  * **DKIM (DomainKeys Identified Mail):** Cryptographic digital signature in the email header verified against the sender's public key published in DNS.
  * **DMARC (Domain-based Message Authentication, Reporting & Conformance):** Policy telling receiving servers what to do if SPF or DKIM fails (none, quarantine, reject).

#### C. Email Artifacts & Server Investigation
* **Client File Formats:**
  * Microsoft Outlook: `.pst` (Personal Storage Table - local archive) and `.ost` (Offline Storage Table - cached Exchange copy).
  * MBOX format: Unix/Linux and Mozilla Thunderbird (plain text files containing sequential messages).
* **Server Logs:**
  * Sendmail configuration: `/etc/mail/sendmail.cf`; logs located in `/var/log/maillog` or `/var/log/mail.log`.
  * Postfix configuration: `/etc/postfix/main.cf`.
  * Correlating headers with server logs: Match the internal queue ID / SMTP transaction ID against server timestamp logs to confirm origin.

#### D. Social Media & Cloud Communications Forensics
* **Public vs. Non-Public Data:**
  * Public profiles, public posts, and open forums can be gathered without a warrant (open-source intelligence / OSINT).
  * Private direct messages, hidden profiles, IP connection logs, and account recovery details require legal process under the Stored Communications Act (18 U.S.C. § 2703).
* **Preservation Letters (18 U.S.C. § 2703(f)):** Formal request commanding an ISP or social media provider to freeze and preserve existing records for 90 days (renewable) while a warrant is secured, preventing account deletion.

---

### Module 12: Mobile Device Forensics & Acquisition (Ch. 12)

#### A. Mobile Acquisition Levels (Pyramid of Forensics)
1. **Manual Acquisition:** Directly interacting with the user interface (touch screen, keypad) and taking photos or screen recordings.
   * *Pros:* Does not modify stored file system internals.
   * *Cons:* Misses deleted data, hidden files, and deep system artifacts; human error prone.
2. **Logical Acquisition:** Extracting data using standard manufacturer APIs, synchronization protocols, or backup utilities (e.g., iTunes backup, Android ADB backup).
   * *Pros:* Fast, readable output of live files, contacts, call logs, SMS.
   * *Cons:* Cannot retrieve unallocated space, carved deleted items, or database slack.
3. **Physical Acquisition (Bit-Stream Image):** Direct bit-by-bit extraction of the raw flash memory chip.
   * *Techniques:* JTAG (Joint Test Action Group boundary scan), ISP (In-System Programming), Chip-off (physically desoldering the eMMC/UFS chip).
   * *Pros:* Extracts complete memory including unallocated space, deleted SQLite records, and hidden partitions.
   * *Cons:* Highly destructive risk, hardware-intensive, thwarted by hardware encryption chips (Apple Secure Enclave, Android Titan M).

#### B. Mobile Artifacts & Storage Mechanics
* **Flash Memory Characteristics:**
  * NAND Flash: Worn out by repeated writes; requires **Wear Leveling** and **TRIM** commands.
  * Garbage collection in flash storage actively wipes deleted sectors in the background, making deleted file recovery far less reliable than on traditional magnetic HDDs.
* **SIM Card Evidence:**
  * **ICCID (Integrated Circuit Card ID):** Globally unique serial number printed on the physical SIM card.
  * **IMSI (International Mobile Subscriber Identity):** Unique identifier identifying the subscriber on the cellular network.
  * **MSISDN:** The actual mobile phone number associated with the SIM.
* **SQLite Databases:**
  * Core storage format for almost all mobile applications (SMS `mmssms.db`, Call Logs, WhatsApp, Safari/Chrome history).
  * Contains Write-Ahead Logs (`.wal`) and rollback journals (`.journal`) that frequently hold uncommitted or recently deleted records.
* **Isolation Procedures:**
  * Devices must be immediately shielded from wireless networks (Cellular, Wi-Fi, Bluetooth) using **Faraday bags**, RF shielding enclosures, or Airplane Mode to prevent remote wipe commands.

---

## 4. Key Distinctions, Formulas & High-Yield Comparison Tables

### Table 1: Linux Ext Inode Addressing Architecture
| Pointer Level | Count in Inode | Points To... | Capacity / Scale |
|---|---|---|---|
| Direct | 12 | Actual Data Blocks | 12 × Block Size (e.g., 48 KB for 4KB blocks) |
| Single Indirect | 1 | Block of Direct Pointers | (Block Size / 4) × Block Size |
| Double Indirect | 1 | Block of Single Indirect Pointers | (Block Size / 4)² × Block Size |
| Triple Indirect | 1 | Block of Double Indirect Pointers | (Block Size / 4)³ × Block Size |

### Table 2: Magic Bytes (File Signatures) Master Reference
| File Type | Header (Hex) | Trailer / Footer (Hex) | Notes |
|---|---|---|---|
| **JPEG / JFIF** | `FF D8 FF E0` or `FF D8 FF E1` | `FF D9` | Bytes past `FF D9` represent appended slack/data |
| **PNG** | `89 50 4E 47 0D 0A 1A 0A` | `49 45 4E 44 AE 42 60 82` | Extremely distinct 8-byte magic header |
| **GIF89a** | `47 49 46 38 39 61` | `00 3B` | Plaintext `GIF89a` |
| **PDF** | `25 50 44 46` (`%PDF`) | `25 25 45 4F 46` (`%%EOF`) | Often has versions up to `%PDF-1.7` |
| **ZIP / DOCX / XLSX** | `50 4B 03 04` | `50 4B 05 06` (end of central dir) | Modern Office files are zipped XML containers |

### Table 3: Email Delivery vs. Retrieval Protocols
| Protocol | Default Port | Encrypted Port | Operation Mode | Server Retention |
|---|---|---|---|---|
| **SMTP** | 25 | 465 / 587 (Submission) | Push (Transfer) | Relays across MTAs |
| **POP3** | 110 | 995 (POP3S) | Pull (Retrieval) | Default: Downloads and deletes |
| **IMAP** | 143 | 993 (IMAPS) | Sync (Retrieval) | Retains state/folders on server |

---

## 5. Active Recall Question Bank & Practical Scenarios

### Conceptual & Applied Questions
1. **Q:** An investigator discovers a file named `report.jpg`. Opening it in an image viewer yields an error. Hex editor examination reveals the first 4 bytes are `50 4B 03 04`. What does this indicate, and what is the investigative next step?  
   * **A:** The file is not a JPEG (`FF D8 FF`); `50 4B 03 04` is the magic signature of a PK ZIP archive or Office Open XML document (DOCX, XLSX, PPTX). The suspect changed the file extension to hide its contents. The investigator should rename the copy to `.zip` or `.docx` and extract/inspect its internal XML files.

2. **Q:** In tracing a spoofed phishing email, you see five `Received:` headers. Which header line contains the IP address of the system that initially submitted the email into the transmission stream?  
   * **A:** The **bottom-most** `Received:` header line. Each subsequent MTA prepends its header on top of previous ones, so the initial hop is at the bottom.

3. **Q:** What is the technical difference between a Linux hard link and soft link when analyzing deleted file remnants?  
   * **A:** A hard link shares the exact inode of the target file. Deleting the original name simply drops the link count by 1; if another hard link exists, the data and inode remain active. A soft link is a completely separate file whose data contains the path string to the target; if the target is deleted, the soft link becomes orphaned ("dangling") and its data cannot be read through the link.

4. **Q:** Why must a mobile device seized at a crime scene be immediately isolated in a Faraday bag or container?  
   * **A:** To prevent incoming cellular, Wi-Fi, or Bluetooth signals that could trigger a remote wipe command sent by the suspect or co-conspirators, which would overwrite flash memory cryptographic keys and destroy user data.

5. **Q:** What is the difference between Drive Slack and RAM Slack?  
   * **A:** RAM slack is the space between the end of logical file data and the end of the current sector (512 bytes). Historically, it was padded with random RAM contents from memory buffers. Drive (file) slack is the unused sectors between the end of the file's last sector and the end of the cluster allocation unit.

---

## 6. High-Density Cheat Sheet Summary
* **RFC 3227 Order of Volatility:** Registers & Cache $\rightarrow$ Routing tables, ARP cache, process table, kernel memory $\rightarrow$ System memory (RAM) $\rightarrow$ Temporary file systems $\rightarrow$ Disk storage $\rightarrow$ Remote logging / network topology $\rightarrow$ Archival media.
* **Ext2/3 Inode Pointers:** 12 direct, 1 single indirect, 1 double indirect, 1 triple indirect.
* **NTFS Alternate Streams Syntax:** `filename.ext:streamname` (checked with `dir /R` or `Get-Content -Stream`).
* **JPEG Boundary Hex:** SOI = `FF D8`, EOI = `FF D9`.
* **EXIF Metadata Tag:** `FF E1`.
* **Forensic Hash Integrity:** Hash of physical drive = Hash of bit-stream image file (MD5 / SHA-256).
* **Steganography LSB:** Replaces least significant bit of color channels; 8 sample bytes required per 1 hidden byte.
* **Email Rule:** Read `Received:` lines from bottom to top; look for internal queue IDs in MTA logs (`/var/log/maillog`).
* **Mobile SIM Identifiers:** ICCID = Card Serial Number; IMSI = Subscriber ID; MSISDN = Phone Number.
