# Solution Prompt: Align Master's Project Report DOCX with Official Template

**Use this prompt with Claude (or another AI) to edit the Microsoft Word report so it is fully aligned with the official template. Work on the actual document; do not summarize or replace it with a short version.**

---

## Document to Edit

- **Report to modify:** The user will provide the DOCX file (or its path). Typically: `Scaler Neovarsity _ Academy Project Report Template (Backend Specialization).docx`.
- **Reference (optional):** The official university template DOCX for formatting rules.

**Rules:**

- Do NOT create a short replacement report. Do NOT summarize. Do NOT discard existing content.
- Work on the actual full report draft. Preserve all useful content already written.
- Improve formatting, structure, tables, captions, numbering, and placeholders only.
- Add clear text placeholders where figures/tables/content are needed. Do NOT generate or embed any images, diagrams, Mermaid, draw.io, PNG/SVG, flowcharts, or charts. Use only the exact placeholder text: `[INSERT FIGURE X.X HERE]` followed by the caption line below it.
- This is a structural pass first; a later pass can expand to ~40 pages. Make the document structurally correct and template-compliant.
- Page numbers below are approximate; preserve the intended section placement logically if pages shift.

---

## PART 1 — GLOBAL RULES (ENTIRE DOCUMENT)

Apply these rules across the whole report:

1. **Page margins**
   - Left: 1.25 inches  
   - Right: 1.25 inches  
   - Top: 1 inch  
   - Bottom: 1 inch  

2. **Font**
   - Entire document: Times New Roman only. No mixed fonts.
   - Main headings: 14 pt, bold, black.
   - Body text: 12 pt, black.
   - Captions for figures/tables: 11 pt or 12 pt Times New Roman, bold label, consistent style.

3. **Line spacing**
   - Body text: 1.5 line spacing.
   - List of Tables, List of Figures, References, and table contents: single spacing (unless visually unsuitable).
   - Remove excessive blank vertical gaps.

4. **Alignment**
   - Title page: centered.
   - Chapter headings / major section headings: centered.
   - Subheadings: left aligned.
   - Body paragraphs: justified.
   - Figure captions: centered below the figure.
   - Table captions: either left aligned or centered above the table—choose one convention and use it consistently.

5. **Titles and numbering**
   - All major titles and subheadings: bold.
   - Tables: numbering like Table 1.1, Table 1.2, Table 4.1, Table 5.1, etc. (chapter-style).
   - Figures: numbering like Figure 1.1, Figure 2.1, etc. (chapter-style).
   - Keep numbering consistent throughout.

6. **Cleanup**
   - Remove stray manual spacing and inconsistent blank lines.
   - Fix broken paragraph flow, misaligned headings, uneven indentation.
   - Ensure section breaks and page breaks are logical.

---

## PART 2 — FRONT MATTER (PAGES 1–4)

### Page 1 — Title Page

- Make the title page clean and fully centered.
- Use this structure in order (each line centered, Times New Roman, consistent spacing):

  1. **Applied Software Project Report**  
  2. **By**  
  3. **William Thomas**  
  4. **Design and Implementation of a Cloud-Native Event-Driven Microservices E-Commerce Platform** (main report title—make this bold and prominent)  
  5. **A Master's Project Report submitted to Scaler Neovarsity - Woolf in partial fulfillment of the requirements for the degree of Master of Science in Computer Science**  
  6. **March 2026**  
  7. **Scaler Mentee Email ID : william.purackalthomas@gmail.com**  
  8. **Thesis Supervisor : Naman Bhalla**  
  9. **Date of Submission :** [Keep the current date if the user has filled it in; otherwise write TO_BE_CONFIRMED]

- Replace any awkward date formatting. Keep the page professional and uncluttered.

### Page 2 — Certification Page

- Keep the existing certification text.
- Center the heading **Certification**.
- Justify the body text.
- Neatly align the supervisor name and signature line at the bottom.
- Remove excess whitespace and keep professional spacing.

### Page 3 — Declaration Page

- Correct **Match 2026** to **March 2026**.
- Center the heading **DECLARATION**.
- Justify the paragraph text.
- Correct grammar and spacing without changing meaning.
- Keep **William Thomas** and the signature/date area properly aligned.
- Make the candidate signature line visually neat.
- Fix any spacing inconsistencies.

### Page 4 — Acknowledgment Page

- Keep the acknowledgment paragraph already in the draft.
- Center the heading **ACKNOWLEDGMENT**.
- Justify the paragraph.
- Remove excess blank lines.
- Make the page visually balanced.

---

## PART 3 — TABLE OF CONTENTS / LIST OF TABLES / LIST OF FIGURES

### Around Page 5 — Table of Contents

- Keep the structure from the report draft.
- Update formatting only: single spacing, headings aligned properly, no awkward blank spaces.
- If an automatic TOC can be generated safely, use it; otherwise clean up the manual TOC.

### Around Page 6 — List of Tables

- The List of Tables must be complete. Replace any placeholder rows with these exact entries (page numbers can be left blank or filled if pagination is available):

  - Table 1.1: Functional Requirements of the E-Commerce Platform  
  - Table 1.2: Non-Functional Requirements of the Platform  
  - Table 4.1: Performance Optimisation Techniques  
  - Table 5.1: User Service Database Tables  
  - Table 5.2: Product Service Database Tables  
  - Table 5.3: Order Service Database Tables  
  - Table 5.4: Payment and Notification Database Tables  
  - Table 6.1: Proposed AWS Infrastructure Components  
  - Table 6.2: Microservices and Their Responsibilities  
  - Table 7.1: Core Technologies Used in the Project  

### Around Page 7 — List of Figures

- Replace placeholders with these entries (page numbers blank or filled consistently):

  - Figure 1.1: High-Level Architecture of the Microservices E-Commerce Platform  
  - Figure 2.1: Use Case Diagram for Customer Interactions  
  - Figure 3.1: Overall Class Diagram Summary of the Microservices System  
  - Figure 4.1: Sequence Diagram of Order Placement Flow  
  - Figure 5.1: Entity Relationship Diagram of the Platform Database  
  - Figure 6.1: Proposed AWS Deployment Architecture  
  - Figure 7.1: Kafka Event-Driven Communication Flow [PLACEHOLDER FOR FUTURE]  
  - Figure 7.2: Docker-Based Local Deployment Architecture [PLACEHOLDER FOR FUTURE]  

---

## PART 4 — BODY SECTIONS (PAGE BY PAGE)

### Section: Applied Software Project (start of body)

- Ensure **Applied Software Project** is styled as a major heading (centered, bold).
- Add a page break before it if needed.

---

### Section: Abstract (around Page 8)

- Keep the abstract content already written.
- Convert it into 2–4 well-formed justified paragraphs.
- Keep it under approximately 300 words.
- Remove any accidental hard line breaks in the middle of sentences.
- Use the heading **Abstract**, centered and bold.
- Make body text justified.
- Remove any leftover placeholder text from the template.

---

### Section: Project Description (around Page 8)

**Current issues to fix:**

- Remove all visible placeholder tokens from the report text, including:
  - **ORDER_PLACEMENT_REQUEST_FLOW**
  - **PROJECT_ANALYSIS**
- Where those markers acted as reminders, replace them with meaningful narrative transitions or figure references.

**Required insertions (in order):**

1. Keep the project description content; after the architecture explanation, add this sentence:  
   **"The overall architecture of the platform is illustrated in Figure 1.1."**

2. On the next line, centered, insert exactly:  
   ** [INSERT FIGURE 1.1 HERE] **

3. Below that, add the caption (centered):  
   **Figure 1.1: High-Level Architecture of the Microservices E-Commerce Platform**

4. Then continue the paragraph after the figure as appropriate.

---

### Section: Requirement Gathering (around Page 9)

Make this section clearly structured with the following subheadings and content.

**Subheading 1: Functional Requirements**

- Convert the current feature-description content into a proper Word table.
- Caption above the table: **Table 1.1: Functional Requirements of the E-Commerce Platform**
- Create a 2-column table: **Feature** | **Description**
- Use all current entries already present in the draft.

**Subheading 2: Non-Functional Requirements**

- Convert the content into a proper 2-column Word table.
- Caption above: **Table 1.2: Non-Functional Requirements of the Platform**

**Subheading 3: Users and Use Cases**

- Keep the current text introducing users.
- Format the list of users neatly.
- Format the primary use cases as bullet points.
- Add this sentence before the use case figure:  
   **"The key user interactions supported by the platform are represented in Figure 2.1."**
- Insert on its own line (centered): ** [INSERT FIGURE 2.1 HERE] **
- Add caption below: **Figure 2.1: Use Case Diagram for Customer Interactions**

**Subheading 4: Feature Set Summary**

- Add a new small table after the use cases.
- Caption: **Table 2.1: Summary of Core Platform Features**
- Columns: **Module** | **Key Capability**
- Rows:

  | Module             | Key Capability                              |
  |--------------------|---------------------------------------------|
  | User Service       | Registration, login, profile management     |
  | Product Service    | Product listing, category management, search|
  | Cart Service       | Add/update/remove cart items                |
  | Order Service      | Order creation, tracking, status updates    |
  | Payment Service    | Payment intent creation and tracking        |
  | Notification Service | Email notifications for system events     |

---

### Section: Class Diagrams (around Page 9)

**Tasks:**

1. Remove visible placeholder tokens (e.g. PROJECT_ANALYSIS, ORDER_PLACEMENT_REQUEST_FLOW). Keep and polish the explanatory content.
2. Add these subheadings in order:
   - Class Diagram Design  
   - Microservice Class Structure  
   - User Service  
   - Product Service  
   - Cart Service  
   - Order Service  
   - Payment Service  
   - Notification Service  

3. Convert each service’s **Entities / Controllers / Service Classes / Repositories** into a structured bulleted format with consistent indentation.

4. After the introductory paragraph, insert (centered): ** [INSERT FIGURE 3.1 HERE] **  
   Caption below: **Figure 3.1: Overall Class Diagram Summary of the Microservices System**

5. Add this note after the figure:  
   **"Figure 3.1 summarises the principal domain classes, service classes, repositories, and controllers across the six microservices."**

6. At the end of the section, add a new summary table:
   - Caption: **Table 3.1: Layered Components Across Microservices**
   - Columns: **Service** | **Entities** | **Controllers** | **Services** | **Repositories**
   - Populate the rows from the current class summary in the report draft (User Service, Product Service, Cart Service, Order Service, Payment Service, Notification Service and their components).

---

### Section: Database Schema Design (around Pages 9–10)

**Critical:** This section must not contain template sample text (e.g. Batches, Students, Mentors). Replace it entirely with the actual project schema.

**Tasks:**

1. **Delete** all template sample schema text from “Sample Schema Design described textually” through any sample batch/student schema content.

2. Replace with actual database schema content for this project. Use these subheadings:
   - Database Architecture  
   - ORM Framework  
   - User Service Schema  
   - Product Service Schema  
   - Order Service Schema  
   - Payment and Notification Schema  
   - Inter-Service Data References  

3. Add actual content: JPA / Spring Data JPA / Hibernate; MySQL for user, product, order, payment, notification; MongoDB for cart; database-per-service pattern.

4. Add these tables with captions above and the specified columns/rows:

   - **Table 5.1: User Service Database Tables**  
     Columns: Table Name | Key Fields | Purpose  
     Rows: app_users; password_reset_tokens (with brief key fields and purpose).

   - **Table 5.2: Product Service Database Tables**  
     Rows: categories; products; product_specifications (with key fields and purpose).

   - **Table 5.3: Order Service Database Tables**  
     Rows: orders; order_items (with key fields and purpose).

   - **Table 5.4: Payment and Notification Database Tables**  
     Rows: payments; notifications (with key fields and purpose).

5. Add one paragraph explaining relationships:
   - Category to Product: one-to-many  
   - Product to ProductSpecification: one-to-many  
   - Order to OrderItem: one-to-many  
   - Cross-service references are ID-based, not foreign keys across databases  

6. Insert figure placeholder (centered): ** [INSERT FIGURE 5.1 HERE] **  
   Caption: **Figure 5.1: Entity Relationship Diagram of the Platform Database**

---

### Section: Feature Development Process (around Page 11)

**Tasks:**

1. Keep focus on **Order Placement** as the key feature.

2. Create these subheadings in order:
   - Feature Overview  
   - API Request Payload  
   - API Gateway Routing  
   - Controller Layer  
   - Service Layer Processing  
   - Database Persistence  
   - Event Publication  
   - Event Consumption  
   - Performance Optimisation  

3. Format the POST endpoint as code or monospaced: **POST /api/orders**

4. Format the example JSON payload as a code block or preformatted block.

5. Add this sentence before the sequence diagram:  
   **"The end-to-end request lifecycle for order placement is illustrated in Figure 4.1."**

6. Insert (centered): ** [INSERT FIGURE 4.1 HERE] **  
   Caption: **Figure 4.1: Sequence Diagram of Order Placement Flow**

7. Convert the optimisation text into a proper table:
   - Caption: **Table 4.1: Performance Optimisation Techniques**
   - Columns: **Optimisation** | **Benefit**
   - Rows:
     - Kafka asynchronous messaging | Decouples services  
     - Redis caching | Faster cart retrieval  
     - Elasticsearch indexing | Faster product search  
     - API Gateway caching | Reduced repeated requests  

8. Remove any visible raw source tags (e.g. ORDER_PLACEMENT_REQUEST_FLOW).

---

### Section: Deployment Flow (around Page 12)

Frame this as a **proposed** (planned) architecture, not an actual deployment; the project currently runs locally in Docker.

**Tasks:**

1. Use these subheadings:
   - Proposed Cloud Deployment Architecture  
   - Infrastructure Architecture  
   - Client Layer  
   - API Gateway Layer  
   - Microservices Layer  
   - Messaging Layer  
   - Data Layer  
   - Containerization  

2. Add wording that this is a proposed or planned AWS deployment architecture.

3. Convert the AWS service list into a proper table:
   - Caption: **Table 6.1: Proposed AWS Infrastructure Components**
   - Columns: **AWS Service** | **Purpose**

4. Convert the service/responsibility list into a proper table:
   - Caption: **Table 6.2: Microservices and Their Responsibilities**

5. **Remove** the line: “You can create this diagram in draw.io and paste into your report.”

6. Replace any ASCII architecture text block with a figure placeholder (centered): ** [INSERT FIGURE 6.1 HERE] **  
   Caption: **Figure 6.1: Proposed AWS Deployment Architecture**

---

### Section: Technologies Used (around Page 12)

**Tasks:**

1. Keep existing technology explanations.

2. Add subheadings for each technology:
   - Spring Boot  
   - Apache Kafka  
   - MySQL  
   - MongoDB  
   - Redis  
   - Elasticsearch  
   - Kong API Gateway  
   - Docker  

3. Convert the section into a cleaner academic style:
   - Short intro paragraph  
   - One subsection per technology  
   - Each subsection: what it is, how it is used in this project, real-world relevance  

4. Add a new summary table at the **start** of the section:
   - Caption: **Table 7.1: Core Technologies Used in the Project**
   - Columns: **Technology** | **Role in Project**
   - Populate from the technologies listed above.

5. Remove visible source markers (PROJECT_ANALYSIS, ORDER_PLACEMENT_REQUEST_FLOW).

6. Add two figure placeholders for future expansion:
   - ** [INSERT FIGURE 7.1 HERE] **  
     Caption: **Figure 7.1: Kafka Event-Driven Communication Flow**
   - ** [INSERT FIGURE 7.2 HERE] **  
     Caption: **Figure 7.2: Docker-Based Local Deployment Architecture**

---

### Section: Conclusion (around Page 13)

- Keep the conclusion content.
- Format into 3–5 clean justified paragraphs.
- Optionally use subheading phrases in the prose: Key Takeaways; Practical Applications; Limitations and Future Improvements.
- Keep the tone academic and polished.

---

### Section: References (around Page 14)

- Keep existing references.
- Convert into a numbered list with consistent formatting.
- Use single line spacing for the list.
- Ensure the heading **References** is centered and bold.
- Remove excess blank pages after references if unnecessary.
- If URLs are present, format them consistently without over-styling.

---

## PART 5 — FIND AND FIX ALL REMAINING PLACEHOLDERS

Search the **entire** report and remove or replace:

- **PROJECT_ANALYSIS**  
- **ORDER_PLACEMENT_REQUEST_FLOW**  
- Any template sample wording that should not appear in the final draft  
- “Use the below format as reference…”  
- “Tip - Make images using draw.io…”  
- “You can create this diagram in draw.io…”  
- Any other leftover instructional text from the template  

Replace with: actual content, a figure placeholder, or remove entirely.

---

## PART 6 — FIGURE PLACEHOLDERS (CONSISTENT FORMAT)

Do **not** embed or generate images. Insert **text only** in this exact format, each on its own line (centered), followed by the caption:

- [INSERT FIGURE 1.1 HERE] → Figure 1.1: High-Level Architecture of the Microservices E-Commerce Platform  
- [INSERT FIGURE 2.1 HERE] → Figure 2.1: Use Case Diagram for Customer Interactions  
- [INSERT FIGURE 3.1 HERE] → Figure 3.1: Overall Class Diagram Summary of the Microservices System  
- [INSERT FIGURE 4.1 HERE] → Figure 4.1: Sequence Diagram of Order Placement Flow  
- [INSERT FIGURE 5.1 HERE] → Figure 5.1: Entity Relationship Diagram of the Platform Database  
- [INSERT FIGURE 6.1 HERE] → Figure 6.1: Proposed AWS Deployment Architecture  
- [INSERT FIGURE 7.1 HERE] → Figure 7.1: Kafka Event-Driven Communication Flow  
- [INSERT FIGURE 7.2 HERE] → Figure 7.2: Docker-Based Local Deployment Architecture  

---

## PART 7 — APPENDIX: POTENTIAL ADDITIONAL FIGURES

At the **end** of the document, add a new section titled:

**Potential Additional Figures for Expansion**

List these suggested future visuals and for each add 1–2 lines on **where** it can be inserted and **why** it strengthens the report:

1. Product Service Detailed ER Diagram  
2. Order and Payment Interaction Diagram  
3. JWT Authentication Flow  
4. Kafka Topic and Event Flow Diagram  
5. Docker Compose Local Infrastructure Diagram  
6. Service-to-Database Mapping Diagram  
7. Product Search Flow with Elasticsearch  
8. Notification Flow using SES  

---

## PART 8 — FINAL QUALITY CHECK

Before considering the edit complete:

1. Every section in the template has real content or a clean placeholder.  
2. Every table has a caption above, consistent style, and aligned text.  
3. Every figure placeholder has the placeholder line and the caption below.  
4. Headings are consistently styled (major: centered, bold; subheadings: left, bold).  
5. Body text is justified.  
6. Random double or triple blank lines are removed.  
7. All template instructions that should not remain are removed.  
8. Existing useful content from the draft is preserved.  
9. Save the result as a **new** DOCX file (do not overwrite the original unless the user asks). Suggested name: **project_report_structured_v1.docx**.

---

## PART 9 — IMAGE RULE (STRICT)

Do **not** generate or embed any of the following:

- Mermaid diagrams  
- draw.io diagrams  
- PNG/SVG or other image files  
- Architecture diagrams  
- Class diagrams  
- ER diagrams  
- Sequence diagrams  
- Flowcharts  
- Charts or graphs  

**Only** insert the exact text placeholder ** [INSERT FIGURE X.X HERE] ** and the caption line below it. The user will insert the actual images later.

---

## Summary for Claude

You are editing a single DOCX file (the user’s Master’s project report). Apply all global formatting (margins, font, spacing, alignment, numbering). Fix front matter (title, certification, declaration, acknowledgment). Populate Table of Contents, List of Tables, and List of Figures. Then work through each body section in order: Applied Software Project, Abstract, Project Description, Requirement Gathering, Class Diagrams, Database Schema Design, Feature Development Process, Deployment Flow, Technologies Used, Conclusion, References. In each section, remove template tokens, add the specified tables and figure placeholders (text only), and add the appendix. Do not create a new short document; edit the existing full draft structurally and preserve all useful content.
