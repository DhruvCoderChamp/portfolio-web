import sys
import subprocess

# Auto-install reportlab if missing
try:
    import reportlab
except ImportError:
    print("Installing reportlab library...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "reportlab"])
    import reportlab

import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas

def create_resume_pdf(filename="resume.pdf"):
    # Target page width/height
    # Margins: 0.5 inch (36 points) for ATS readability and fitting single page
    margin = 36
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=margin,
        rightMargin=margin,
        topMargin=margin,
        bottomMargin=margin
    )
    
    styles = getSampleStyleSheet()
    
    # Custom colors
    primary_color = colors.HexColor("#1A365D") # Navy
    text_color = colors.HexColor("#2D3748") # Dark Grey
    accent_color = colors.HexColor("#4A5568") # Slate Grey
    line_color = colors.HexColor("#CBD5E0") # Light Grey border
    
    # Custom styles
    title_style = ParagraphStyle(
        'NameHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=22,
        leading=26,
        alignment=1, # Center
        textColor=primary_color
    )
    
    contact_style = ParagraphStyle(
        'ContactInfo',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=11,
        alignment=1, # Center
        textColor=text_color
    )
    
    section_title_style = ParagraphStyle(
        'SectionTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=13,
        textColor=primary_color,
        spaceAfter=3
    )
    
    body_style = ParagraphStyle(
        'BodyTextCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=text_color
    )
    
    bold_body_style = ParagraphStyle(
        'BoldBodyTextCustom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=12,
        textColor=text_color
    )
    
    bullet_style = ParagraphStyle(
        'BulletCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=11.5,
        textColor=text_color,
        leftIndent=12,
        firstLineIndent=-12,
        spaceAfter=2
    )

    story = []

    # 1. HEADER SECTION
    story.append(Paragraph("DHRUV VINAY JHA", title_style))
    story.append(Spacer(1, 4))
    
    contact_text = (
        "+91-8600576927 &nbsp;|&nbsp; "
        "jhadhruv09@gmail.com &nbsp;|&nbsp; "
        "<a href='https://www.linkedin.com/in/dhruv-jha09/' color='#1A365D'>LinkedIn</a> &nbsp;|&nbsp; "
        "<a href='https://github.com/DhruvCoderChamp' color='#1A365D'>GitHub</a> &nbsp;|&nbsp; "
        "<a href='https://leetcode.com/u/dhruvj7/' color='#1A365D'>LeetCode</a>"
    )
    story.append(Paragraph(contact_text, contact_style))
    story.append(Spacer(1, 8))

    # Helper function for sections
    def add_section_header(title):
        header_table = Table(
            [[Paragraph(title, section_title_style)]],
            colWidths=[doc.width]
        )
        header_table.setStyle(TableStyle([
            ('LINEBELOW', (0,0), (-1,-1), 1, primary_color),
            ('BOTTOMPADDING', (0,0), (-1,-1), 2),
            ('TOPPADDING', (0,0), (-1,-1), 0),
            ('LEFTPADDING', (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ]))
        story.append(header_table)
        story.append(Spacer(1, 4))

    # 2. PROFESSIONAL SUMMARY
    add_section_header("PROFESSIONAL SUMMARY")
    summary_text = (
        "Backend Developer with 2+ years of experience in Java, Spring Boot, Microservices, Docker & "
        "Kubernetes, building secure registration, authentication, and OTP-driven workflows for a "
        "large-scale UK pension platform at TCS with a <b>75% latency reduction</b>. Skilled in "
        "building local-first and AI-powered applications with Rust, React, and TypeScript. "
        "<b>AWS Certified</b> | <b>300+ DSA problems solved</b>."
    )
    story.append(Paragraph(summary_text, body_style))
    story.append(Spacer(1, 8))

    # 3. EXPERIENCE
    add_section_header("EXPERIENCE")
    
    # Role 1: TCS
    tcs_header_left = Paragraph("<b>Tata Consultancy Services</b> – NEST UK Pension Scheme", bold_body_style)
    tcs_header_right = Paragraph("June 2024 – Present", ParagraphStyle('RightText', parent=bold_body_style, alignment=2))
    
    tcs_sub_left = Paragraph("<i>Backend Developer | Spring Boot Microservices</i>", ParagraphStyle('ItalicText', parent=body_style))
    tcs_sub_right = Paragraph("<i>Bangalore, India</i>", ParagraphStyle('ItalicRight', parent=body_style, alignment=2))
    
    # Table for alignment
    t1 = Table([[tcs_header_left, tcs_header_right], [tcs_sub_left, tcs_sub_right]], colWidths=[doc.width*0.7, doc.width*0.3])
    t1.setStyle(TableStyle([
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(t1)
    story.append(Spacer(1, 3))
    
    # TCS Bullets
    tcs_bullets = [
        "<b>Registration & Login:</b> Architected and developed Spring Boot microservices for member registration, login, eligibility validation, and OTP verification, powering Enrolled Member and Self-Employed journeys on the <b>NEST UK Pension platform</b>.",
        "<b>Performance:</b> Optimized API performance using Java 8 CompletableFuture, multithreading, and thread pools, <b>reducing response latency by 75%</b>.",
        "<b>API Integration:</b> Designed and integrated RESTful APIs with Angular for secure member onboarding, connecting to external services to validate identity, enrollment status, and eligibility.",
        "<b>OTP Security:</b> Built secure OTP verification workflows with email/SMS notifications, retry limits, expiry validation, and fallback mechanisms.",
        "<b>Deployment & Ops:</b> Containerized microservices with Docker, contributed to CI/CD pipelines, and used Elasticsearch (ELK Stack) with correlation UUIDs to trace and resolve production issues."
    ]
    for bullet in tcs_bullets:
        story.append(Paragraph(f"&bull; {bullet}", bullet_style))
    story.append(Spacer(1, 6))

    # Role 2: Easyops
    easyops_header_left = Paragraph("<b>Easyops Technologies</b>", bold_body_style)
    easyops_header_right = Paragraph("Sept 2023 – Feb 2024", ParagraphStyle('RightText2', parent=bold_body_style, alignment=2))
    
    easyops_sub_left = Paragraph("<i>Software Engineer Intern</i>", ParagraphStyle('ItalicText2', parent=body_style))
    easyops_sub_right = Paragraph("<i>Bangalore, India</i>", ParagraphStyle('ItalicRight2', parent=body_style, alignment=2))
    
    t2 = Table([[easyops_header_left, easyops_header_right], [easyops_sub_left, easyops_sub_right]], colWidths=[doc.width*0.7, doc.width*0.3])
    t2.setStyle(TableStyle([
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(t2)
    story.append(Spacer(1, 3))
    
    easyops_bullets = [
        "Developed Spring Boot microservices with Eureka Service Discovery and API Gateway for dynamic service registration and routing.",
        "Implemented Order–Inventory integration using OpenFeign, <b>reducing processing latency by 40%</b>.",
        "Collaborated in an Agile environment, contributing to sprint planning, stand-ups, and timely feature delivery."
    ]
    for bullet in easyops_bullets:
        story.append(Paragraph(f"&bull; {bullet}", bullet_style))
    story.append(Spacer(1, 8))

    # 4. PROJECTS
    add_section_header("PROJECTS")
    
    # Project 1: Tessera
    p1_header_left = Paragraph("<b>Tessera – Local-First Desktop AI Agent Workspace</b> &nbsp;|&nbsp; <a href='https://aiarchitectslabs.github.io/tessera' color='#1A365D'>aiarchitectslabs.github.io/tessera</a>", bold_body_style)
    p1_table = Table([[p1_header_left]], colWidths=[doc.width])
    p1_table.setStyle(TableStyle([
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(p1_table)
    story.append(Spacer(1, 2))
    
    tessera_bullets = [
        "Built Tessera, a local-first desktop AI agent workspace using <b>Tauri 2, Rust, Bun, React, Vite, and TypeScript</b>.",
        "Developed a secure Bun sidecar runtime for playbook execution, WebSocket/HTTP communication, MCP hosting, and local workspace automation.",
        "Designed a typed monorepo architecture with Bun workspaces, Zod schemas, shared contracts, and plugin SDK support.",
        "Implemented secure frontend-runtime transport with bearer-token auth, origin validation, loopback binding, and closed CORS defaults."
    ]
    for bullet in tessera_bullets:
        story.append(Paragraph(f"&bull; {bullet}", bullet_style))
    story.append(Spacer(1, 4))
    
    # Project 2: MyMorning
    p2_header_left = Paragraph("<b>MyMorning – Subscription-based Food Ordering Platform</b> &nbsp;|&nbsp; <a href='https://mymorning.in' color='#1A365D'>mymorning.in</a>", bold_body_style)
    p2_table = Table([[p2_header_left]], colWidths=[doc.width])
    p2_table.setStyle(TableStyle([
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(p2_table)
    story.append(Spacer(1, 2))
    
    mymorning_bullets = [
        "Developed and deployed a full-stack web application with Admin and User dashboards, serving <b>100+ active users</b>.",
        "Designed Admin Dashboard to manage orders, products, and customers, enabling <b>real-time analytics</b> and operational control.",
        "Implemented User Dashboard with a subscription-based model and dynamic menu access, improving user engagement.",
        "Collaborated with client to gather requirements, design workflows, and deliver scalable features aligned with business needs."
    ]
    for bullet in mymorning_bullets:
        story.append(Paragraph(f"&bull; {bullet}", bullet_style))
    story.append(Spacer(1, 8))

    # 5. TECHNICAL SKILLS
    add_section_header("TECHNICAL SKILLS")
    
    skills = [
        ("Backend:", "Java, Spring Boot, Spring Security, Spring Cloud, Hibernate, RESTful APIs, API Design"),
        ("Frontend & Desktop:", "React, TypeScript, Angular, JavaScript, Tauri 2, Rust, Vite"),
        ("Databases & Messaging:", "MySQL, PostgreSQL, MongoDB, Apache Kafka"),
        ("Cloud & DevOps:", "AWS, Docker, Kubernetes, Git, CI/CD, Elasticsearch (ELK Stack)"),
        ("AI & Architecture:", "LangChain4j, OpenAI, RAG, MCP, Microservices, Event-Driven Architecture, Distributed Systems, Multithreading")
    ]
    
    skills_table_data = []
    for category, items in skills:
        skills_table_data.append([
            Paragraph(f"<b>{category}</b>", body_style),
            Paragraph(items, body_style)
        ])
    
    skills_table = Table(skills_table_data, colWidths=[doc.width*0.22, doc.width*0.78])
    skills_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1),
        ('TOPPADDING', (0,0), (-1,-1), 1),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(skills_table)
    story.append(Spacer(1, 8))

    # 6. ACHIEVEMENTS & AWARDS
    add_section_header("ACHIEVEMENTS & AWARDS")
    
    achievements = [
        "<b>On-the-Spot Award:</b> Awarded for delivering high-quality features across multiple production releases at TCS.",
        "<b>300+ DSA Problems:</b> Solved on LeetCode and GeeksforGeeks, showcasing strong problem-solving skills.",
        "<b>TCS CodeVita:</b> Secured <b>Rank 2473 out of 68,000+</b> participants.",
        "<b>AWS Certified:</b> AWS Certified Cloud Practitioner."
    ]
    for ach in achievements:
        story.append(Paragraph(f"&bull; {ach}", bullet_style))
    story.append(Spacer(1, 8))

    # 7. EDUCATION
    add_section_header("EDUCATION")
    
    edu_left = Paragraph("<b>University of Mumbai</b>", bold_body_style)
    edu_right = Paragraph("July 2019 – June 2023", ParagraphStyle('EduRight', parent=bold_body_style, alignment=2))
    edu_sub_left = Paragraph("B.E., Computer Science and Engineering | CGPA: 8.48", body_style)
    edu_sub_right = Paragraph("Mumbai, India", ParagraphStyle('EduSubRight', parent=body_style, alignment=2))
    
    edu_table = Table([[edu_left, edu_right], [edu_sub_left, edu_sub_right]], colWidths=[doc.width*0.7, doc.width*0.3])
    edu_table.setStyle(TableStyle([
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(edu_table)

    # Build the document
    doc.build(story)
    print(f"Generated PDF: {filename}")

if __name__ == "__main__":
    create_resume_pdf()
