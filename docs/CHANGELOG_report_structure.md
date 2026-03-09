# Changelog: Report Structure Alignment

**Source report:** `C:\Users\willi\Downloads\Scaler Neovarsity _ Academy Project Report Template (Backend Specialization).docx`  
**Output:** `C:\Users\willi\Downloads\project_report_structured_v1.docx`

This changelog describes the structural and formatting changes applied by the alignment script. **To generate the output DOCX**, run the Python script (see [../scripts/README_report_align.md](../scripts/README_report_align.md)).

---

## Formatting fixes applied

- Page margins set to Left 1.25 in, Right 1.25 in, Top 1 in, Bottom 1 in
- Entire document set to Times New Roman; main headings 14 pt bold, body 12 pt, captions 11 pt
- Line spacing: body 1.5; TOC / List of Tables / List of Figures / References single spacing where applicable
- Alignment: title page and major headings centered; subheadings left; body justified; figure captions centered
- All major titles and subheadings set bold; consistent table/figure numbering (Table 1.1, Figure 1.1, etc.)
- Removed stray manual spacing and inconsistent blank lines where detected
- "Match 2026" corrected to "March 2026" (Declaration page)

---

## Tables added/converted

- **Table 1.1:** Functional Requirements of the E-Commerce Platform
- **Table 1.2:** Non-Functional Requirements of the Platform
- **Table 2.1:** Summary of Core Platform Features
- **Table 3.1:** Layered Components Across Microservices
- **Table 4.1:** Performance Optimisation Techniques
- **Table 5.1:** User Service Database Tables
- **Table 5.2:** Product Service Database Tables
- **Table 5.3:** Order Service Database Tables
- **Table 5.4:** Payment and Notification Database Tables
- **Table 6.1:** Proposed AWS Infrastructure Components
- **Table 6.2:** Microservices and Their Responsibilities
- **Table 7.1:** Core Technologies Used in the Project

---

## Figure placeholders inserted

- **[INSERT FIGURE 1.1 HERE]** – High-Level Architecture of the Microservices E-Commerce Platform
- **[INSERT FIGURE 2.1 HERE]** – Use Case Diagram for Customer Interactions
- **[INSERT FIGURE 3.1 HERE]** – Overall Class Diagram Summary of the Microservices System
- **[INSERT FIGURE 4.1 HERE]** – Sequence Diagram of Order Placement Flow
- **[INSERT FIGURE 5.1 HERE]** – Entity Relationship Diagram of the Platform Database
- **[INSERT FIGURE 6.1 HERE]** – Proposed AWS Deployment Architecture
- **[INSERT FIGURE 7.1 HERE]** – Kafka Event-Driven Communication Flow
- **[INSERT FIGURE 7.2 HERE]** – Docker-Based Local Deployment Architecture

---

## Template instructional text removed

- Tokens **PROJECT_ANALYSIS** and **ORDER_PLACEMENT_REQUEST_FLOW** removed from visible text
- Phrases removed: "Use the below format as reference…", "Tip - Make images using draw.io…", "You can create this diagram in draw.io and paste into your report."
- "Match 2026" corrected to "March 2026"

---

## List of Tables / List of Figures

- List of Tables populated with entries for Table 1.1 through Table 7.1 (page numbers to be updated after final pagination)
- List of Figures populated with entries for Figure 1.1 through Figure 7.2 (page numbers to be updated after final pagination)

---

## Sections still needing more content later

- **Abstract:** Ensure 2–4 well-formed justified paragraphs, under ~300 words
- **Requirement Gathering:** Ensure all feature entries in tables match your draft wording
- **Class Diagrams:** Ensure Table 3.1 and narrative match your draft
- **Database Schema Design:** Ensure any template sample text (Batches, Students, Mentors) is fully replaced by project schema; add relationship paragraph (Category–Product, Order–OrderItem, cross-service ID references)
- **Feature Development Process:** Format `POST /api/orders` and example JSON as code/preformatted blocks
- **Conclusion:** Optional subheadings in prose (Key Takeaways, Practical Applications, Limitations and Future Improvements)
- **References:** Numbered list, consistent format; remove unnecessary blank pages after
- **Title page:** Confirm Date of Submission or set to TO_BE_CONFIRMED

---

## Appendix added

- **Potential Additional Figures for Expansion** section at end of document with eight suggested figures and where to insert them.
