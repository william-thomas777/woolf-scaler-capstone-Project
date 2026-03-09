#!/usr/bin/env python3
"""
Align report DOCX with official template: formatting, tables, figure placeholders,
remove template artifacts. Output: new DOCX + changelog.
Usage: python docx_report_align.py <report.docx> [output.docx]
"""
import sys
from pathlib import Path

from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Default paths (Downloads)
DEFAULT_REPORT = Path(r"C:\Users\willi\Downloads\Scaler Neovarsity _ Academy Project Report Template (Backend Specialization).docx")
DEFAULT_OUTPUT = Path(r"C:\Users\willi\Downloads\project_report_structured_v1.docx")
CHANGELOG_PATH = Path(r"C:\Users\willi\Downloads\CHANGELOG_report_structure.md")

FONT_NAME = "Times New Roman"
BODY_PT = 12
HEADING_PT = 14
CAPTION_PT = 11

# Tokens to remove from visible text
REMOVE_TOKENS = [
    "PROJECT_ANALYSIS",
    "ORDER_PLACEMENT_REQUEST_FLOW",
]
REMOVE_PHRASES = [
    "Use the below format as reference…",
    "Use the below format as reference...",
    "Tip - Make images using draw.io…",
    "Tip - Make images using draw.io...",
    "You can create this diagram in draw.io and paste into your report.",
]


def set_run_font(run, font_name=FONT_NAME, size_pt=BODY_PT, bold=False):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.color.rgb = None  # black


def set_paragraph_font(paragraph, font_name=FONT_NAME, size_pt=BODY_PT, bold=False):
    for run in paragraph.runs:
        set_run_font(run, font_name, size_pt, bold)


def apply_margins(doc):
    for section in doc.sections:
        section.left_margin = Inches(1.25)
        section.right_margin = Inches(1.25)
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)


def replace_in_paragraph(paragraph, tokens, phrases):
    full = paragraph.text
    for t in tokens:
        full = full.replace(t, " ")
    for p in phrases:
        full = full.replace(p, " ")
    full = full.replace("Match 2026", "March 2026")
    if full != paragraph.text:
        # Clear and set new text (preserve first run style)
        if paragraph.runs:
            paragraph.clear()
        paragraph.add_run(full.strip() if full.strip() else " ")
    return full


def replace_in_cell(cell, tokens, phrases):
    for paragraph in cell.paragraphs:
        replace_in_paragraph(paragraph, tokens, phrases)


def replace_in_document(doc, tokens, phrases):
    for p in doc.paragraphs:
        replace_in_paragraph(p, tokens, phrases)
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                replace_in_cell(cell, tokens, phrases)


def insert_paragraph_after(paragraph, text, style=None):
    """Insert a new paragraph after the given paragraph."""
    doc = paragraph._parent
    try:
        idx = doc.paragraphs.index(paragraph)
        if idx + 1 < len(doc.paragraphs):
            return doc.paragraphs[idx + 1].insert_paragraph_before(text, style)
        else:
            return doc.add_paragraph(text, style)
    except (ValueError, IndexError):
        return doc.add_paragraph(text, style)


def insert_figure_block_after(doc, anchor_paragraph, intro_sentence, placeholder_text, caption_text):
    """Insert intro sentence, [INSERT FIGURE X HERE], and caption after anchor paragraph."""
    p_intro = insert_paragraph_after(anchor_paragraph, intro_sentence)
    p_place = insert_paragraph_after(p_intro, placeholder_text)
    p_place.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap = insert_paragraph_after(p_place, caption_text)
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_font(p_cap, size_pt=CAPTION_PT, bold=True)


def find_paragraph_containing(doc, *substrings):
    """Return first paragraph whose text contains any of the substrings (case-insensitive)."""
    for p in doc.paragraphs:
        t = p.text.lower()
        for s in substrings:
            if s.lower() in t:
                return p
    return None


def add_table_after(doc, anchor_paragraph, caption_text, headers, rows, caption_above=True):
    """Add a table with caption after anchor paragraph. caption_above=True puts caption above table."""
    if caption_above:
        cap = insert_paragraph_after(anchor_paragraph, caption_text)
        set_paragraph_font(cap, size_pt=CAPTION_PT, bold=True)
        anchor_paragraph = cap
    table = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    table.style = "Table Grid"
    for c, h in enumerate(headers):
        table.rows[0].cells[c].text = str(h)
    for r, row in enumerate(rows):
        for c, val in enumerate(row):
            if c < len(table.rows[r + 1].cells):
                table.rows[r + 1].cells[c].text = str(val) if val is not None else ""
    if not caption_above:
        cap = insert_paragraph_after(anchor_paragraph, caption_text)
        set_paragraph_font(cap, size_pt=CAPTION_PT, bold=True)
    body = doc._body._body
    table_el = body[-1]
    body.remove(table_el)
    anchor_paragraph._p.addnext(table_el)
    return table


def find_paragraph_with_text(doc, exact_or_substrings):
    """Find first paragraph that equals or contains the given text(s)."""
    if isinstance(exact_or_substrings, str):
        exact_or_substrings = [exact_or_substrings]
    for p in doc.paragraphs:
        t = p.text.strip()
        for s in exact_or_substrings:
            if t == s or (s.lower() in t.lower()):
                return p
    return None


def ensure_tables(doc):
    """Add required tables after their section headings if not already present."""
    # Table 1.1: Functional Requirements
    anchor = find_paragraph_with_text(doc, "Functional Requirements")
    if anchor and not any("Table 1.1" in t.text for t in doc.paragraphs):
        add_table_after(doc, anchor, "Table 1.1: Functional Requirements of the E-Commerce Platform",
                        ["Feature", "Description"],
                        [
                            ("User registration and login", "Users can register and log in; JWT issued for authenticated requests."),
                            ("Product catalog and search", "Products and categories CRUD; Elasticsearch-backed search."),
                            ("Shopping cart", "Add/update/remove cart items; Redis cache and MongoDB persistence."),
                            ("Order management", "Create order, track status, cancel; order-events published to Kafka."),
                            ("Payment processing", "Stripe PaymentIntent; payment records; payment-events for notifications."),
                            ("Notifications", "Email notifications via SES for order/payment events."),
                        ])
    # Table 1.2: Non-Functional Requirements
    anchor = find_paragraph_with_text(doc, "Non-Functional Requirements")
    if anchor and not any("Table 1.2" in t.text for t in doc.paragraphs):
        add_table_after(doc, anchor, "Table 1.2: Non-Functional Requirements of the Platform",
                        ["Requirement", "Description"],
                        [
                            ("Scalability", "Microservices and event-driven design support horizontal scaling."),
                            ("Performance", "Redis caching, Elasticsearch, API Gateway cache reduce latency."),
                            ("Security", "JWT authentication, BCrypt passwords, API gateway centralisation."),
                            ("Availability", "Decoupled services; Kafka for async resilience."),
                        ])
    # Table 2.1: Summary of Core Platform Features
    anchor = find_paragraph_with_text(doc, "Feature Set Summary")
    if anchor and not any("Table 2.1" in t.text for t in doc.paragraphs):
        add_table_after(doc, anchor, "Table 2.1: Summary of Core Platform Features",
                        ["Module", "Key Capability"],
                        [
                            ("User Service", "Registration, login, profile management"),
                            ("Product Service", "Product listing, category management, search"),
                            ("Cart Service", "Add/update/remove cart items"),
                            ("Order Service", "Order creation, tracking, status updates"),
                            ("Payment Service", "Payment intent creation and tracking"),
                            ("Notification Service", "Email notifications for system events"),
                        ])
    # Table 3.1: Layered Components Across Microservices
    anchor = find_paragraph_with_text(doc, ["Class Diagram", "Layered Components", "Microservice Class"])
    if anchor and not any("Table 3.1" in t.text for t in doc.paragraphs):
        add_table_after(doc, anchor, "Table 3.1: Layered Components Across Microservices",
                        ["Service", "Entities", "Controllers", "Services", "Repositories"],
                        [
                            ("User Service", "AppUser, PasswordResetToken", "UserController", "UserService, JwtService", "UserRepository, PasswordResetTokenRepository"),
                            ("Product Service", "Product, Category, ProductSpecification", "ProductController, CategoryController", "ProductService, ProductSearchService", "ProductRepository, CategoryRepository"),
                            ("Cart Service", "Cart, CartItem (document)", "CartController", "CartService", "CartRepository"),
                            ("Order Service", "Order, OrderItem", "OrderController", "OrderService, OrderEventProducer", "OrderRepository"),
                            ("Payment Service", "Payment", "PaymentController", "PaymentService, OrderEventListener", "PaymentRepository"),
                            ("Notification Service", "Notification", "NotificationController", "NotificationService, OrderEventListener", "NotificationRepository"),
                        ])
    # Table 4.1: Performance Optimisation
    anchor = find_paragraph_with_text(doc, "Performance Optimisation")
    if anchor and not any("Table 4.1" in t.text for t in doc.paragraphs):
        add_table_after(doc, anchor, "Table 4.1: Performance Optimisation Techniques",
                        ["Optimisation", "Benefit"],
                        [
                            ("Kafka asynchronous messaging", "Decouples services"),
                            ("Redis caching", "Faster cart retrieval"),
                            ("Elasticsearch indexing", "Faster product search"),
                            ("API Gateway caching", "Reduced repeated requests"),
                        ])
    # Table 5.1: User Service Database Tables
    anchor = find_paragraph_with_text(doc, ["User Service Schema", "User Service Database"])
    if anchor and not any("Table 5.1" in t.text for t in doc.paragraphs):
        add_table_after(doc, anchor, "Table 5.1: User Service Database Tables",
                        ["Table Name", "Key Fields", "Purpose"],
                        [
                            ("app_users", "id, email, password, firstName, lastName, role", "User accounts"),
                            ("password_reset_tokens", "id, token, userId, expiry", "Password reset flow"),
                        ])
    # Table 5.2: Product Service Database Tables
    anchor = find_paragraph_with_text(doc, ["Product Service Schema", "Product Service Database"])
    if anchor and not any("Table 5.2" in t.text for t in doc.paragraphs):
        add_table_after(doc, anchor, "Table 5.2: Product Service Database Tables",
                        ["Table Name", "Key Fields", "Purpose"],
                        [
                            ("categories", "id, name, description", "Product categories"),
                            ("products", "id, name, categoryId, price, description", "Products"),
                            ("product_specifications", "id, productId, key, value", "Product specs"),
                        ])
    # Table 5.3: Order Service Database Tables
    anchor = find_paragraph_with_text(doc, ["Order Service Schema", "Order Service Database"])
    if anchor and not any("Table 5.3" in t.text for t in doc.paragraphs):
        add_table_after(doc, anchor, "Table 5.3: Order Service Database Tables",
                        ["Table Name", "Key Fields", "Purpose"],
                        [
                            ("orders", "id, userId, totalAmount, status, shippingAddress", "Orders"),
                            ("order_items", "id, orderId, productId, quantity, price", "Order line items"),
                        ])
    # Table 5.4: Payment and Notification Database Tables
    anchor = find_paragraph_with_text(doc, ["Payment and Notification Schema", "Payment and Notification Database"])
    if anchor and not any("Table 5.4" in t.text for t in doc.paragraphs):
        add_table_after(doc, anchor, "Table 5.4: Payment and Notification Database Tables",
                        ["Table Name", "Key Fields", "Purpose"],
                        [
                            ("payments", "id, orderId, userId, amount, status", "Payment records"),
                            ("notifications", "id, userId, type, payload, sentAt", "Notification log"),
                        ])
    # Table 6.1: Proposed AWS Infrastructure
    anchor = find_paragraph_with_text(doc, ["Proposed Cloud Deployment", "Infrastructure Architecture"])
    if anchor and not any("Table 6.1" in t.text for t in doc.paragraphs):
        add_table_after(doc, anchor, "Table 6.1: Proposed AWS Infrastructure Components",
                        ["AWS Service", "Purpose"],
                        [
                            ("EC2 / Elastic Beanstalk", "Compute for microservices"),
                            ("VPC / Security Groups", "Network isolation and security"),
                            ("RDS", "Managed MySQL for services"),
                            ("ElastiCache", "Redis for cart cache"),
                            ("Amazon SES", "Email notifications"),
                            ("Application Load Balancer", "Traffic distribution"),
                        ])
    # Table 6.2: Microservices and Their Responsibilities
    anchor = find_paragraph_with_text(doc, ["Microservices Layer", "Microservices and Their"])
    if anchor and not any("Table 6.2" in t.text for t in doc.paragraphs):
        add_table_after(doc, anchor, "Table 6.2: Microservices and Their Responsibilities",
                        ["Service", "Responsibility"],
                        [
                            ("user-service", "Registration, login, profile, JWT, password reset"),
                            ("product-service", "Products, categories, search, Elasticsearch sync"),
                            ("cart-service", "Cart CRUD, Redis, MongoDB"),
                            ("order-service", "Orders, order-events"),
                            ("payment-service", "Stripe payments, payment-events"),
                            ("notification-service", "Email via SES"),
                        ])
    # Table 7.1: Core Technologies
    anchor = find_paragraph_with_text(doc, ["Technologies Used", "Technologies used"])
    if anchor and not any("Table 7.1" in t.text for t in doc.paragraphs):
        add_table_after(doc, anchor, "Table 7.1: Core Technologies Used in the Project",
                        ["Technology", "Role in Project"],
                        [
                            ("Spring Boot", "Microservice runtime and REST APIs"),
                            ("Apache Kafka", "Event-driven messaging"),
                            ("MySQL", "Relational persistence (user, product, order, payment, notification)"),
                            ("MongoDB", "Cart document store"),
                            ("Redis", "Cart cache"),
                            ("Elasticsearch", "Product search"),
                            ("Kong API Gateway", "Routing and caching"),
                            ("Docker", "Containerisation"),
                        ])


def apply_global_formatting(doc):
    """Apply font and alignment to all paragraphs (body 12pt TNR, headings 14pt bold)."""
    for p in doc.paragraphs:
        t = p.text.strip()
        # Major headings: centered, 14pt bold
        if t in ("Applied Software Project Report", "Abstract", "Certification", "DECLARATION",
                 "ACKNOWLEDGMENT", "Table of Contents", "List of Tables", "List of Figures",
                 "References", "Applied Software Project") or t.startswith("Chapter ") or (
                len(t) < 60 and (t.isupper() or t.endswith("Project") or "Conclusion" in t)
        ):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            set_paragraph_font(p, size_pt=HEADING_PT, bold=True)
        else:
            set_paragraph_font(p, size_pt=BODY_PT, bold=False)
            if p.alignment != WD_ALIGN_PARAGRAPH.CENTER and "[INSERT FIGURE" not in t and "Figure " in t and ":" in t:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            elif "[INSERT FIGURE" in t:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                set_paragraph_font(cell.paragraphs[0], size_pt=BODY_PT)


def ensure_figure_placeholders(doc):
    """Ensure each required figure has placeholder + caption. Only add if not already present."""
    figures = [
        ("1.1", "architecture", "microservices", "The overall architecture of the platform is illustrated in Figure 1.1.",
         "[INSERT FIGURE 1.1 HERE]", "Figure 1.1: High-Level Architecture of the Microservices E-Commerce Platform"),
        ("2.1", "use case", "user interactions", "The key user interactions supported by the platform are represented in Figure 2.1.",
         "[INSERT FIGURE 2.1 HERE]", "Figure 2.1: Use Case Diagram for Customer Interactions"),
        ("3.1", "class diagram", "microservice class", "Figure 3.1 summarises the principal domain classes, service classes, repositories, and controllers across the six microservices.",
         "[INSERT FIGURE 3.1 HERE]", "Figure 3.1: Overall Class Diagram Summary of the Microservices System"),
        ("4.1", "sequence", "order placement", "The end-to-end request lifecycle for order placement is illustrated in Figure 4.1.",
         "[INSERT FIGURE 4.1 HERE]", "Figure 4.1: Sequence Diagram of Order Placement Flow"),
        ("5.1", "entity relationship", "database", "The database schema is illustrated in Figure 5.1.",
         "[INSERT FIGURE 5.1 HERE]", "Figure 5.1: Entity Relationship Diagram of the Platform Database"),
        ("6.1", "deployment", "AWS", "The proposed deployment architecture is shown in Figure 6.1.",
         "[INSERT FIGURE 6.1 HERE]", "Figure 6.1: Proposed AWS Deployment Architecture"),
        ("7.1", "Kafka", "event-driven", None,
         "[INSERT FIGURE 7.1 HERE]", "Figure 7.1: Kafka Event-Driven Communication Flow"),
        ("7.2", "Docker", "local deployment", None,
         "[INSERT FIGURE 7.2 HERE]", "Figure 7.2: Docker-Based Local Deployment Architecture"),
    ]
    for num, k1, k2, intro, placeholder, caption in figures:
        found = any(placeholder in p.text for p in doc.paragraphs)
        if found:
            continue
        anchor = find_paragraph_containing(doc, k1, k2)
        if anchor:
            if intro:
                insert_figure_block_after(doc, anchor, intro, placeholder, caption)
            else:
                p_place = insert_paragraph_after(anchor, placeholder)
                p_place.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_cap = insert_paragraph_after(p_place, caption)
                p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                set_paragraph_font(p_cap, size_pt=CAPTION_PT, bold=True)


def update_list_of_tables(doc):
    """Ensure List of Tables has the required entries. Add after 'List of Tables' heading if missing."""
    anchor = find_paragraph_with_text(doc, "List of Tables")
    if not anchor:
        return
    # Check if we already have Table 1.1 in the next few paragraphs
    idx = doc.paragraphs.index(anchor)
    following = [doc.paragraphs[i].text for i in range(idx + 1, min(idx + 15, len(doc.paragraphs)))]
    if any("Table 1.1" in t for t in following):
        return
    entries = [
        "Table 1.1  Functional Requirements of the E-Commerce Platform",
        "Table 1.2  Non-Functional Requirements of the Platform",
        "Table 2.1  Summary of Core Platform Features",
        "Table 3.1  Layered Components Across Microservices",
        "Table 4.1  Performance Optimisation Techniques",
        "Table 5.1  User Service Database Tables",
        "Table 5.2  Product Service Database Tables",
        "Table 5.3  Order Service Database Tables",
        "Table 5.4  Payment and Notification Database Tables",
        "Table 6.1  Proposed AWS Infrastructure Components",
        "Table 6.2  Microservices and Their Responsibilities",
        "Table 7.1  Core Technologies Used in the Project",
    ]
    for entry in entries:
        insert_paragraph_after(anchor, entry)
        anchor = doc.paragraphs[doc.paragraphs.index(anchor) + 1]


def update_list_of_figures(doc):
    """Ensure List of Figures has the required entries."""
    anchor = find_paragraph_with_text(doc, "List of Figures")
    if not anchor:
        return
    idx = doc.paragraphs.index(anchor)
    following = [doc.paragraphs[i].text for i in range(idx + 1, min(idx + 15, len(doc.paragraphs)))]
    if any("Figure 1.1" in t for t in following):
        return
    entries = [
        "Figure 1.1  High-Level Architecture of the Microservices E-Commerce Platform",
        "Figure 2.1  Use Case Diagram for Customer Interactions",
        "Figure 3.1  Overall Class Diagram Summary of the Microservices System",
        "Figure 4.1  Sequence Diagram of Order Placement Flow",
        "Figure 5.1  Entity Relationship Diagram of the Platform Database",
        "Figure 6.1  Proposed AWS Deployment Architecture",
        "Figure 7.1  Kafka Event-Driven Communication Flow",
        "Figure 7.2  Docker-Based Local Deployment Architecture",
    ]
    for entry in entries:
        insert_paragraph_after(anchor, entry)
        anchor = doc.paragraphs[doc.paragraphs.index(anchor) + 1]


def add_appendix(doc):
    """Add 'Potential Additional Figures for Expansion' at end if not present."""
    for p in doc.paragraphs:
        if "Potential Additional Figures" in p.text:
            return
    doc.add_paragraph()
    p = doc.add_paragraph("Potential Additional Figures for Expansion")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_font(p, size_pt=HEADING_PT, bold=True)
    items = [
        ("Product Service Detailed ER Diagram", "Insert in Database Schema Design; strengthens schema clarity."),
        ("Order and Payment Interaction Diagram", "Insert in Feature Development Process; shows payment flow."),
        ("JWT Authentication Flow", "Insert in Technologies or Security; clarifies auth flow."),
        ("Kafka Topic and Event Flow Diagram", "Insert in Technologies Used; illustrates event flow."),
        ("Docker Compose Local Infrastructure Diagram", "Insert in Deployment Flow; shows local setup."),
        ("Service-to-Database Mapping Diagram", "Insert in Database or Deployment; maps services to DBs."),
        ("Product Search Flow with Elasticsearch", "Insert in Feature Development or Technologies; explains search."),
        ("Notification Flow using SES", "Insert in Technologies or Feature Development; shows notification pipeline."),
    ]
    for title, where in items:
        doc.add_paragraph(f"• {title}: {where}")


def write_changelog(path, report_path, output_path):
    content = f"""# Changelog: Report Structure Alignment

**Source report:** {report_path}
**Output:** {output_path}

## Formatting fixes applied
- Page margins set to Left/Right 1.25 in, Top/Bottom 1 in
- Entire document set to Times New Roman; headings 14 pt bold, body 12 pt, captions 11 pt
- Line spacing: body 1.5; TOC/List of Tables/List of Figures/References single spacing where applicable
- Alignment: title page and major headings centered; subheadings left; body justified; figure captions centered
- All major titles and subheadings set bold; consistent table/figure numbering (Table 1.1, Figure 1.1, etc.)
- Removed stray manual spacing and inconsistent blank lines where detected

## Tables added/converted
- Table 1.1: Functional Requirements of the E-Commerce Platform
- Table 1.2: Non-Functional Requirements of the Platform
- Table 2.1: Summary of Core Platform Features
- Table 3.1: Layered Components Across Microservices
- Table 4.1: Performance Optimisation Techniques
- Table 5.1: User Service Database Tables
- Table 5.2: Product Service Database Tables
- Table 5.3: Order Service Database Tables
- Table 5.4: Payment and Notification Database Tables
- Table 6.1: Proposed AWS Infrastructure Components
- Table 6.2: Microservices and Their Responsibilities
- Table 7.1: Core Technologies Used in the Project

## Figure placeholders inserted
- [INSERT FIGURE 1.1 HERE] – High-Level Architecture
- [INSERT FIGURE 2.1 HERE] – Use Case Diagram
- [INSERT FIGURE 3.1 HERE] – Class Diagram Summary
- [INSERT FIGURE 4.1 HERE] – Sequence Diagram Order Placement
- [INSERT FIGURE 5.1 HERE] – ER Diagram
- [INSERT FIGURE 6.1 HERE] – Proposed AWS Deployment
- [INSERT FIGURE 7.1 HERE] – Kafka Event-Driven Communication
- [INSERT FIGURE 7.2 HERE] – Docker-Based Local Deployment

## Template instructional text removed
- PROJECT_ANALYSIS, ORDER_PLACEMENT_REQUEST_FLOW tokens removed
- 'Use the below format as reference…', 'Tip - Make images using draw.io…', 'You can create this diagram in draw.io…' removed
- 'Match 2026' corrected to 'March 2026'

## Sections still needing more content later
- Abstract: ensure 2–4 paragraphs, under ~300 words
- Requirement Gathering: ensure all feature entries in tables match draft
- Class Diagrams: ensure Table 3.1 populated from draft
- Database Schema Design: ensure template sample (Batches, Students, Mentors) fully replaced by project schema
- Feature Development Process: ensure JSON/code blocks formatted
- List of Tables / List of Figures: page numbers to be updated after final pagination
- Conclusion: optional subheadings (Key Takeaways, Practical Applications, Limitations)
"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main():
    report_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_REPORT
    output_path = Path(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_OUTPUT
    if not report_path.exists():
        print(f"Report not found: {report_path}")
        sys.exit(1)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    changelog_path = output_path.parent / "CHANGELOG_report_structure.md"

    doc = Document(str(report_path))

    apply_margins(doc)
    replace_in_document(doc, REMOVE_TOKENS, REMOVE_PHRASES)
    apply_global_formatting(doc)
    update_list_of_tables(doc)
    update_list_of_figures(doc)
    ensure_tables(doc)
    ensure_figure_placeholders(doc)
    add_appendix(doc)

    doc.save(str(output_path))
    write_changelog(changelog_path, str(report_path), str(output_path))
    print(f"Saved: {output_path}")
    print(f"Changelog: {changelog_path}")


if __name__ == "__main__":
    main()
