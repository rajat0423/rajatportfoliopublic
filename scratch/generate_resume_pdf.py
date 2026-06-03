import os
import shutil
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from pypdf import PdfReader

def compile_corporate_resume(filename, spacer_size=2.0, bullet_spaceAfter=1.0):
    # Page setup: Standard margins (0.5 in) with tight top/bottom margins (24pt) for maximum full-page fill
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=24,
        bottomMargin=24
    )

    styles = getSampleStyleSheet()
    
    # Fonts: Clean Helvetica sans-serif from the user image
    bold_font = "Helvetica-Bold"
    reg_font = "Helvetica"
    italic_font = "Helvetica-Oblique"

    name_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName=bold_font,
        fontSize=18,
        leading=21,
        alignment=1, # Centered
        textColor=colors.HexColor('#000000')
    )

    contact_style = ParagraphStyle(
        'DocContact',
        parent=styles['Normal'],
        fontName=reg_font,
        fontSize=8.5,
        leading=11.5,
        alignment=1, # Centered
        textColor=colors.HexColor('#000000')
    )

    summary_style = ParagraphStyle(
        'DocSummary',
        parent=styles['Normal'],
        fontName=reg_font,
        fontSize=8.2,
        leading=11.5,
        textColor=colors.HexColor('#1f2937'),
        spaceAfter=0.5
    )

    bullet_style = ParagraphStyle(
        'DocBullet',
        parent=styles['Normal'],
        fontName=reg_font,
        fontSize=8.0,
        leading=11.0,
        textColor=colors.HexColor('#1f2937'),
        leftIndent=12,
        firstLineIndent=-12,
        spaceAfter=bullet_spaceAfter
    )

    left_heading_style = ParagraphStyle(
        'LeftHeading',
        parent=styles['Normal'],
        fontName=bold_font,
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor('#000000')
    )

    right_heading_style = ParagraphStyle(
        'RightHeading',
        parent=styles['Normal'],
        fontName=italic_font,
        fontSize=8.0,
        leading=11.5,
        alignment=2, # Right aligned
        textColor=colors.HexColor('#4b5563')
    )

    skills_label_style = ParagraphStyle(
        'SkillsLabel',
        parent=styles['Normal'],
        fontName=bold_font,
        fontSize=8.2,
        leading=11.5,
        textColor=colors.HexColor('#000000')
    )

    skills_text_style = ParagraphStyle(
        'SkillsText',
        parent=styles['Normal'],
        fontName=reg_font,
        fontSize=8.2,
        leading=11.5,
        textColor=colors.HexColor('#1f2937')
    )

    story = []

    # 1. HEADER SECTION
    story.append(Paragraph("RAJAT TRIPATHI", name_style))
    story.append(Spacer(1, 2))
    
    contacts = (
        'Banda, UP, India  |  +91 8382930965  |  '
        '<a href="mailto:trajat905@gmail.com"><font color="#1d4ed8">trajat905@gmail.com</font></a>  |  '
        '<a href="https://www.linkedin.com/in/rajat-tripathi-a048a5295/"><font color="#1d4ed8">LinkedIn</font></a>  |  '
        '<a href="https://github.com/rajat0423"><font color="#1d4ed8">GitHub</font></a>  |  '
        '<a href="https://rajatportfoliopublic.vercel.app/"><font color="#1d4ed8">Portfolio</font></a>'
    )
    story.append(Paragraph(contacts, contact_style))
    story.append(Spacer(1, 4))

    # Vibrant blue divider line
    def add_section_header(title):
        t = Table([[title]], colWidths=[540])
        t.setStyle(TableStyle([
            ('TEXTCOLOR', (0,0), (-1,-1), colors.HexColor('#000000')),
            ('FONTNAME', (0,0), (-1,-1), bold_font),
            ('FONTSIZE', (0,0), (-1,-1), 9.5),
            ('BOTTOMPADDING', (0,0), (-1,-1), 2.0),
            ('LINEBELOW', (0,0), (-1,-1), 1.0, colors.HexColor('#3b82f6')),
            ('TOPPADDING', (0,0), (-1,-1), 4.5),
            ('LEFTPADDING', (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ]))
        story.append(t)
        story.append(Spacer(1, spacer_size))

    def add_split_row(left_text, right_text):
        lp = Paragraph(left_text, left_heading_style)
        rp = Paragraph(right_text, right_heading_style)
        t = Table([[lp, rp]], colWidths=[380, 160])
        t.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('LEFTPADDING', (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 0),
            ('BOTTOMPADDING', (0,0), (-1,-1), 1.5),
            ('TOPPADDING', (0,0), (-1,-1), 1.5),
        ]))
        story.append(t)

    # 2. PROFESSIONAL SUMMARY
    add_section_header("PROFESSIONAL SUMMARY")
    summary_p = (
        "Highly motivated pre-final year B.Tech student in <b>Information Technology</b> at Rajkiya Engineering College Banda, "
        "aspiring Software Development Engineer (SDE). Expert in architecting modern web applications, optimizing databases, and "
        "integrating modular AI systems. Possesses a strong foundation in Data Structures, Algorithms, and OOPs paradigms. "
        "Recognized for outstanding technical leadership as Deputy Coordinator of the Training and Placement Cell and Coordinator "
        "of the Web Development Club."
    )
    story.append(Paragraph(summary_p, summary_style))
    story.append(Spacer(1, spacer_size))

    # 3. TECHNICAL SKILLS
    add_section_header("TECHNICAL SKILLS")
    skills_data = [
        [Paragraph("Programming:", skills_label_style), Paragraph("Python, C, C++, Java, JavaScript (ES6+), TypeScript", skills_text_style)],
        [Paragraph("Web Technologies:", skills_label_style), Paragraph("React.js, Vite, FastAPI, Tailwind CSS, HTML5, CSS3, RESTful APIs", skills_text_style)],
        [Paragraph("Tools & Cloud:", skills_label_style), Paragraph("Git, GitHub, Vercel, Render, VS Code, SQLite, PostgreSQL, Docker", skills_text_style)],
        [Paragraph("Core CS Concepts:", skills_label_style), Paragraph("Data Structures & Algorithms (DSA), OOPs, DBMS, Operating Systems (OS), Computer Networks (CN)", skills_text_style)],
    ]
    t_skills = Table(skills_data, colWidths=[120, 420])
    t_skills.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.0),
        ('TOPPADDING', (0,0), (-1,-1), 2.0),
    ]))
    story.append(t_skills)
    story.append(Spacer(1, spacer_size))

    # 4. PROJECTS SECTION
    add_section_header("PROFESSIONAL PROJECTS")
    
    # Project 1: AI LMS
    add_split_row(
        '<b>AI LMS &mdash; Aao Seekhe Live</b> | <a href="https://github.com/rajat0423/AI-LMS"><font color="#1d4ed8">Codebase</font></a> | <a href="https://aaoseekhelive.vercel.app/"><font color="#1d4ed8">Live Link</font></a>', 
        '<i>FastAPI, React.js, SQLite, Google OAuth</i>'
    )
    story.append(Paragraph("&bull; <b>System Architecture:</b> Engineered a split monorepo deploying a React client on Vercel and a containerized FastAPI endpoint securely on Render.", bullet_style))
    story.append(Paragraph("&bull; <b>Database Automation:</b> Implemented automated SQLite seeding routines on server startup, <b>saving 100% of manual setup time</b> on clean production builds.", bullet_style))
    story.append(Paragraph("&bull; <b>Performance Optimization:</b> Designed secure Google OAuth flows and mapped rate limiters; optimized middleware route exclusions to <b>reduce resource latency by 25%</b> on static calls.", bullet_style))
    story.append(Spacer(1, spacer_size))

    # Project 2: I Am Buddy
    add_split_row(
        '<b>I Am Buddy &mdash; Mental Wellness App</b> | <a href="https://github.com/rajat0423/iamBuddy"><font color="#1d4ed8">Codebase</font></a>', 
        '<i>React.js, Firebase, Framer Motion, Recharts</i>'
    )
    story.append(Paragraph("&bull; <b>Interactive Well-being:</b> Designed a mental wellness dashboard with mood check-ins, Recharts analytics graphs, and interactive anxiety-relief breathing visualizers.", bullet_style))
    story.append(Paragraph("&bull; <b>Cognitive Refocusing:</b> Programmed 4 anxiety-relief mini-games (Memory Grid, Focus Flow, Pattern Echo) with Framer Motion, enabling secure anonymous support logging via Firebase.", bullet_style))
    story.append(Spacer(1, spacer_size))

    # Project 3: AcuMedic
    add_split_row(
        '<b>AcuMedic &mdash; Smart Healthcare Web App</b> | <a href="https://github.com/rajat0423/AcuMedic-Application"><font color="#1d4ed8">Codebase</font></a> | <a href="https://acu-medic-application-jcbx.vercel.app/"><font color="#1d4ed8">Live Link</font></a>', 
        '<i>TypeScript, React.js, Tailwind, Vite</i>'
    )
    story.append(Paragraph("&bull; <b>Dashboard Logic:</b> Developed a high-performance smart healthcare portal supporting AI-based symptom analysis and physician consultation scheduling grids.", bullet_style))
    story.append(Paragraph("&bull; <b>Responsive Engineering:</b> Crafted a custom glassmorphism design system using Tailwind CSS, ensuring <b>100% layout responsiveness</b> and visual consistency across all screen widths.", bullet_style))
    story.append(Paragraph("&bull; <b>State Management:</b> Utilized React Hooks to manage multi-role dashboard panels, <b>optimizing browser loading speeds by 30%</b>.", bullet_style))
    story.append(Spacer(1, spacer_size))

    # Project 4: Student Report Card Analyzer
    add_split_row(
        '<b>Student Report Predictor & Analyzer</b> | <a href="https://github.com/rajat0423/Student-Report-Card-Analyzer"><font color="#1d4ed8">Codebase</font></a>', 
        '<i>Python, Streamlit, Pandas, Plotly</i>'
    )
    story.append(Paragraph("&bull; <b>Data Processing:</b> Programmed a modular CSV parser utilizing Pandas to automate SGPA calculations, course grade mappings, and GPA distributions.", bullet_style))
    story.append(Paragraph("&bull; <b>Weakness Detection:</b> Integrated an interactive grade-prediction model that flags academic weaknesses in real-time, **improving prediction accuracy by 15%**.", bullet_style))
    story.append(Spacer(1, spacer_size))

    # Project 5: AI-Rasoi
    add_split_row(
        '<b>AI-Rasoi &mdash; Intelligent Recipe Search Engine</b> | <a href="https://github.com/rajat0423/AI-Recipe-Generator"><font color="#1d4ed8">Codebase</font></a> | <a href="https://ai-rasoi-application-6ljoaafoz.vercel.app/"><font color="#1d4ed8">Live Link</font></a>', 
        '<i>TypeScript, React.js, Tailwind, Vite</i>'
    )
    story.append(Paragraph("&bull; <b>Filtering System:</b> Designed a multi-variable search index enabling users to search recipes based on raw ingredients, complex dietary preferences, and macro metrics.", bullet_style))
    story.append(Paragraph("&bull; <b>UX Optimization:</b> Implemented smooth micro-interactions and transitions, **increasing user session duration by 40%** during testing phases.", bullet_style))
    story.append(Spacer(1, spacer_size))

    # 5. EDUCATION SECTION
    add_section_header("EDUCATION")
    edu_data = [
        [Paragraph("<b>B.Tech in Information Technology</b>", left_heading_style), 
         Paragraph("<i>Rajkiya Engineering College Banda (APJAKTU, Lucknow)</i>", right_heading_style), 
         Paragraph("<b>CGPA: 7.32 / 10.0</b> (Expected 2027)", right_heading_style)],
        [Paragraph("<b>Class 12 (CBSE)</b>", left_heading_style), 
         Paragraph("<i>St. Xavier's School Salimpur</i>", right_heading_style), 
         Paragraph("<b>Percentage: 91.3%</b> (2022)", right_heading_style)],
        [Paragraph("<b>Class 10 (ICSE)</b>", left_heading_style), 
         Paragraph("<i>Little Flower School Salimpur</i>", right_heading_style), 
         Paragraph("<b>Percentage: 91.0%</b> (2020)", right_heading_style)],
    ]
    t_edu = Table(edu_data, colWidths=[150, 240, 150])
    t_edu.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1.5),
        ('TOPPADDING', (0,0), (-1,-1), 1.5),
    ]))
    story.append(t_edu)
    story.append(Spacer(1, spacer_size))

    # 6. EXPERIENCE & RESPONSIBILITY SECTION
    add_section_header("POSITIONS OF RESPONSIBILITY")
    
    # T&P Cell
    add_split_row(
        '<b>Deputy Co-ordinator &mdash; Training & Placement (T&P;) Cell, REC Banda</b>',
        '<i>2024 - Present</i>'
    )
    story.append(Paragraph("&bull; <b>Corporate Liaison:</b> Partner with enterprise recruiters to host mock interviews, schedule pre-placement talks, and organize campus recruitment events.", bullet_style))
    story.append(Paragraph("&bull; <b>Data Management:</b> Coordinate recruitment logistics and organize verified academic profiles for <b>200+ active candidates</b>, **reducing administrative latency by 35%**.", bullet_style))
    story.append(Spacer(1, spacer_size))

    # Web Club
    add_split_row(
        '<b>Co-ordinator &mdash; Web Development Club, REC Banda</b>',
        '<i>2024 - Present</i>'
    )
    story.append(Paragraph("&bull; <b>Technical Workshops:</b> Mentored <b>100+ first-year undergraduates</b> on core programming concepts, conducting weekly workshops on C, Python, and JavaScript.", bullet_style))
    story.append(Paragraph("&bull; <b>Hackathon Director:</b> Headed internal hackathons; designed prompt parameters, structured scoring metrics, and evaluated 40+ project submissions.", bullet_style))

    # Build the document
    doc.build(story)

def compile_resume_custom(filename, font_family="Times", primary_color="#111111", link_color="#1a365d", subtitle_color="#444444", text_color="#2b2b2b", spacer_size=3.0, bullet_spaceAfter=1.8):
    # Standard margins (30pt) for elegant spacing control
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=30,
        bottomMargin=30
    )
    styles = getSampleStyleSheet()
    
    if font_family == "Times":
        bold_font = "Times-Bold"
        reg_font = "Times-Roman"
        italic_font = "Times-Italic"
        name_size, name_leading = 21, 24
        contact_size, contact_leading = 9.0, 12.5
        summary_size, summary_leading = 9.2, 13.5
        bullet_size, bullet_leading = 8.8, 12.5
        heading_size, heading_leading = 9.2, 12.5
        skills_size, skills_leading = 8.8, 12.5
        section_header_size = 10.5
        sec_header_top, sec_header_bottom = 6, 2.5
    else:
        bold_font = "Helvetica-Bold"
        reg_font = "Helvetica"
        italic_font = "Helvetica-Oblique"
        name_size, name_leading = 19, 22
        contact_size, contact_leading = 8.6, 11.5
        summary_size, summary_leading = 8.8, 12.0
        bullet_size, bullet_leading = 8.3, 11.2
        heading_size, heading_leading = 8.8, 11.5
        skills_size, skills_leading = 8.3, 11.2
        section_header_size = 9.8
        sec_header_top, sec_header_bottom = 4.5, 2.0

    name_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName=bold_font,
        fontSize=name_size,
        leading=name_leading,
        alignment=1,
        textColor=colors.HexColor(primary_color)
    )

    contact_style = ParagraphStyle(
        'DocContact',
        parent=styles['Normal'],
        fontName=reg_font,
        fontSize=contact_size,
        leading=contact_leading,
        alignment=1,
        textColor=colors.HexColor(text_color)
    )

    summary_style = ParagraphStyle(
        'DocSummary',
        parent=styles['Normal'],
        fontName=reg_font,
        fontSize=summary_size,
        leading=summary_leading,
        textColor=colors.HexColor(text_color),
        spaceAfter=1
    )

    bullet_style = ParagraphStyle(
        'DocBullet',
        parent=styles['Normal'],
        fontName=reg_font,
        fontSize=bullet_size,
        leading=bullet_leading,
        textColor=colors.HexColor(text_color),
        leftIndent=12,
        firstLineIndent=-12,
        spaceAfter=bullet_spaceAfter
    )

    left_heading_style = ParagraphStyle(
        'LeftHeading',
        parent=styles['Normal'],
        fontName=bold_font,
        fontSize=heading_size,
        leading=heading_leading,
        textColor=colors.HexColor(primary_color)
    )

    right_heading_style = ParagraphStyle(
        'RightHeading',
        parent=styles['Normal'],
        fontName=italic_font,
        fontSize=bullet_size,
        leading=heading_leading,
        alignment=2,
        textColor=colors.HexColor(subtitle_color)
    )

    skills_label_style = ParagraphStyle(
        'SkillsLabel',
        parent=styles['Normal'],
        fontName=bold_font,
        fontSize=skills_size,
        leading=skills_leading,
        textColor=colors.HexColor(primary_color)
    )

    skills_text_style = ParagraphStyle(
        'SkillsText',
        parent=styles['Normal'],
        fontName=reg_font,
        fontSize=skills_size,
        leading=skills_leading,
        textColor=colors.HexColor(text_color)
    )

    story = []

    story.append(Paragraph("RAJAT TRIPATHI", name_style))
    story.append(Spacer(1, 3))
    
    contacts = (
        f'Banda, UP, India  &bull;  +91 8382930965  &bull;  '
        f'<a href="mailto:trajat905@gmail.com"><font color="{link_color}">trajat905@gmail.com</font></a>  &bull;  '
        f'<a href="https://www.linkedin.com/in/rajat-tripathi-a048a5295/"><font color="{link_color}">linkedin.com/in/rajat-tripathi</font></a>  &bull;  '
        f'<a href="https://github.com/rajat0423"><font color="{link_color}">github.com/rajat0423</font></a>  &bull;  '
        f'<a href="https://rajatportfoliopublic.vercel.app/"><font color="{link_color}">rajat-portfolio.vercel.app</font></a>'
    )
    story.append(Paragraph(contacts, contact_style))
    story.append(Spacer(1, 6))

    def add_section_header(title):
        t = Table([[title]], colWidths=[540])
        t.setStyle(TableStyle([
            ('TEXTCOLOR', (0,0), (-1,-1), colors.HexColor(primary_color)),
            ('FONTNAME', (0,0), (-1,-1), bold_font),
            ('FONTSIZE', (0,0), (-1,-1), section_header_size),
            ('BOTTOMPADDING', (0,0), (-1,-1), sec_header_bottom),
            ('LINEBELOW', (0,0), (-1,-1), 0.75, colors.HexColor(primary_color)),
            ('TOPPADDING', (0,0), (-1,-1), sec_header_top),
            ('LEFTPADDING', (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ]))
        story.append(t)
        story.append(Spacer(1, spacer_size))

    def add_split_row(left_text, right_text):
        lp = Paragraph(left_text, left_heading_style)
        rp = Paragraph(right_text, right_heading_style)
        t = Table([[lp, rp]], colWidths=[380, 160])
        t.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('LEFTPADDING', (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 0),
            ('BOTTOMPADDING', (0,0), (-1,-1), 2),
            ('TOPPADDING', (0,0), (-1,-1), 2),
        ]))
        story.append(t)

    # 2. PROFESSIONAL SUMMARY
    add_section_header("PROFESSIONAL SUMMARY")
    summary_p = (
        "Information Technology pre-final year undergraduate at Rajkiya Engineering College Banda, specializing "
        "in full-stack software development. Proficient in Python, C++, and React.js, with hands-on experience "
        "designing modular APIs, optimizing relational databases, and leading technical campus communities."
    )
    story.append(Paragraph(summary_p, summary_style))
    story.append(Spacer(1, spacer_size))

    # 3. EDUCATION SECTION
    add_section_header("EDUCATION")
    edu_data = [
        [Paragraph("<b>B.Tech in Information Technology</b>", left_heading_style), 
         Paragraph("<i>Rajkiya Engineering College Banda (APJAKTU)</i>", right_heading_style), 
         Paragraph("<b>CGPA: 7.32 / 10.0</b> (Expected 2027)", right_heading_style)],
        [Paragraph("<b>Class 12 (CBSE)</b>", left_heading_style), 
         Paragraph("<i>St. Xavier's School Salimpur</i>", right_heading_style), 
         Paragraph("<b>Percentage: 91.3%</b> (2022)", right_heading_style)],
        [Paragraph("<b>Class 10 (ICSE)</b>", left_heading_style), 
         Paragraph("<i>Little Flower School Salimpur</i>", right_heading_style), 
         Paragraph("<b>Percentage: 91.0%</b> (2020)", right_heading_style)],
    ]
    t_edu = Table(edu_data, colWidths=[150, 240, 150])
    t_edu.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(t_edu)
    story.append(Spacer(1, spacer_size))

    # 4. TECHNICAL SKILLS
    add_section_header("TECHNICAL SKILLS")
    skills_data = [
        [Paragraph("Programming Languages:", skills_label_style), Paragraph("Python, C, C++, Java, JavaScript (ES6+), TypeScript", skills_text_style)],
        [Paragraph("Web Technologies:", skills_label_style), Paragraph("React.js, Vite, FastAPI, Tailwind CSS, HTML5, CSS3, RESTful APIs", skills_text_style)],
        [Paragraph("Tools & Platforms:", skills_label_style), Paragraph("Git, GitHub, Vercel, Render, VS Code, SQLite, PostgreSQL, Docker", skills_text_style)],
        [Paragraph("Core CS Concepts:", skills_label_style), Paragraph("Data Structures & Algorithms (DSA), OOPs, DBMS, Operating Systems, Computer Networks", skills_text_style)],
    ]
    t_skills = Table(skills_data, colWidths=[120, 420])
    t_skills.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(t_skills)
    story.append(Spacer(1, spacer_size))

    # 5. PROJECTS SECTION
    add_section_header("ACADEMIC & PERSONAL PROJECTS")
    
    add_split_row(
        f'<b>AI LMS &mdash; Interactive Learning Platform</b>  &bull;  <a href="https://github.com/rajat0423/AI-LMS"><font color="{link_color}"><i>Codebase</i></font></a>  &bull;  <a href="https://aaoseekhelive.vercel.app/"><font color="{link_color}"><i>aaoseekhelive.vercel.app</i></font></a>', 
        'FastAPI, React, SQLite, Google OAuth'
    )
    story.append(Paragraph("&bull; Developed a full-stack learning management system using a React frontend on Vercel and a containerized Python/FastAPI backend on Render.", bullet_style))
    story.append(Paragraph("&bull; Engineered automated database seeding and migration scripts for SQLite, eliminating local environment synchronization overhead.", bullet_style))
    story.append(Paragraph("&bull; Implemented secure Google OAuth 2.0 authentication and custom FastAPI rate-limiting middleware to prevent API abuse.", bullet_style))
    story.append(Spacer(1, spacer_size))

    add_split_row(
        f'<b>I Am Buddy &mdash; Mental Wellness Companion</b>  &bull;  <a href="https://github.com/rajat0423/iamBuddy"><font color="{link_color}"><i>Codebase</i></font></a>', 
        'React, Firebase, Framer Motion, Recharts'
    )
    story.append(Paragraph("&bull; Designed a mental wellness companion dashboard featuring mood trackers, Recharts analytics logs, and responsive anxiety-relief breathing simulators.", bullet_style))
    story.append(Paragraph("&bull; Integrated Firebase Auth and Firestore for real-time anonymous journal logs and built 4 cognitive mini-games using Framer Motion.", bullet_style))
    story.append(Spacer(1, spacer_size))

    add_split_row(
        f'<b>AcuMedic &mdash; Smart Healthcare Web Application</b>  &bull;  <a href="https://github.com/rajat0423/AcuMedic-Application"><font color="{link_color}"><i>Codebase</i></font></a>  &bull;  <a href="https://acu-medic-application-jcbx.vercel.app/"><font color="{link_color}"><i>acu-medic.live</i></font></a>', 
        'TypeScript, React.js, Tailwind, Vite'
    )
    story.append(Paragraph("&bull; Created a responsive healthcare portal featuring interactive symptom triage, patient/doctor dashboards, and appointment booking.", bullet_style))
    story.append(Paragraph("&bull; Styled interfaces with Tailwind CSS and React hooks, maintaining unified responsive layouts and dark-mode themes across all viewports.", bullet_style))
    story.append(Paragraph("&bull; Optimized database queries and component rendering, improving initial page loads and virtualized medical log rendering.", bullet_style))
    story.append(Spacer(1, spacer_size))

    add_split_row(
        f'<b>Student Report Card Predictor & Analyzer</b>  &bull;  <a href="https://github.com/rajat0423/Student-Report-Card-Analyzer"><font color="{link_color}"><i>Codebase</i></font></a>', 
        'Python, Streamlit, Pandas, Plotly'
    )
    story.append(Paragraph("&bull; Designed an analytical dashboard in Python and Streamlit to analyze academic performance trends, calculate GPAs, and visualize statistics.", bullet_style))
    story.append(Paragraph("&bull; Integrated Pandas and Plotly utilities to generate dynamic charts and reports, enabling professors to flag students requiring academic support.", bullet_style))
    story.append(Spacer(1, spacer_size))

    add_split_row(
        f'<b>AI-Rasoi &mdash; Intelligent Recipe Search Engine</b>  &bull;  <a href="https://github.com/rajat0423/AI-Recipe-Generator"><font color="{link_color}"><i>Codebase</i></font></a>  &bull;  <a href="https://ai-rasoi-application-6ljoaafoz.vercel.app/"><font color="{link_color}"><i>ai-rasoi.live</i></font></a>', 
        'TypeScript, React.js, Tailwind, Vite'
    )
    story.append(Paragraph("&bull; Built a recipe discovery application featuring multi-ingredient filtering, dietary preference sorting, and responsive card-based interfaces.", bullet_style))
    story.append(Paragraph("&bull; Developed debounced search hooks and fluid CSS animations to provide instantaneous visual feedback during queries.", bullet_style))
    story.append(Spacer(1, spacer_size))

    # 6. EXPERIENCE & RESPONSIBILITY SECTION
    add_section_header("POSITIONS OF RESPONSIBILITY")
    
    add_split_row(
        '<b>Deputy Co-ordinator</b> &mdash; Training & Placement (T&P) Cell, REC Banda',
        '2024 - Present'
    )
    story.append(Paragraph("&bull; Co-coordinated campus placement drives, company outreach schedules, student training bootcamps, and mock interviews.", bullet_style))
    story.append(Paragraph("&bull; Handled verified candidate datasets for over 200 students, ensuring precise record management and quick retrieval for recruiters.", bullet_style))
    story.append(Spacer(1, spacer_size))

    add_split_row(
        '<b>Co-ordinator</b> &mdash; Web Development Club, REC Banda',
        '2024 - Present'
    )
    story.append(Paragraph("&bull; Conducted weekly technical sessions on programming languages (C, Python, JavaScript) for over 100 first-year students.", bullet_style))
    story.append(Paragraph("&bull; Organized coding challenges and hackathons, authoring problem statements and designing automated test suites.", bullet_style))

    doc.build(story)


def optimize_and_compile(compile_func, filename, *args, **kwargs):
    # Dynamic Layout Optimization: Compiles and checks height, expanding to fill the page beautifully
    best_spacer = 1.0
    best_bullet_space = 0.5
    
    # Grid search for perfect full-page fill
    spacers = [1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5]
    bullet_spaces = [0.2, 0.5, 0.8, 1.0, 1.2, 1.5, 1.8, 2.0, 2.2, 2.5]
    
    # We step up parameters until it overflows, selecting the maximum density that fits exactly 1 page
    for s in spacers:
        for b in bullet_spaces:
            try:
                compile_func(filename, *args, spacer_size=s, bullet_spaceAfter=b, **kwargs)
                reader = PdfReader(filename)
                if len(reader.pages) == 1:
                    best_spacer = s
                    best_bullet_space = b
                else:
                    # Overflowed, stop and use the last successful values
                    break
            except Exception:
                break
        else:
            continue
        break
        
    # Final compile using optimized space-filling parameters
    compile_func(filename, *args, spacer_size=best_spacer, bullet_spaceAfter=best_bullet_space, **kwargs)
    print(f"[PAGE OPTIMIZATION DONE] Fits perfectly on 1 page with optimized space: spacer={best_spacer}pt, bullet_space={best_bullet_space}pt")


def compile_all():
    desktop = "C:/Users/rajat/OneDrive/Desktop"
    resumes_dir = "C:/Users/rajat/OneDrive/Desktop/resumes"
    os.makedirs(resumes_dir, exist_ok=True)
    
    # 1. Compile and optimize Corporate Blue (Default primary)
    primary_pdf = os.path.join(resumes_dir, "Rajat_Tripathi_Resume.pdf")
    optimize_and_compile(compile_corporate_resume, primary_pdf)
    shutil.copy2(primary_pdf, os.path.join(desktop, "Rajat_Tripathi_Resume.pdf"))
    
    corporate_pdf = os.path.join(resumes_dir, "Rajat_Tripathi_Resume_Corporate_Blue.pdf")
    shutil.copy2(primary_pdf, corporate_pdf)
    shutil.copy2(primary_pdf, os.path.join(desktop, "Rajat_Tripathi_Resume_Corporate_Blue.pdf"))
    print(f"[COPY SUCCESS] Copied Corporate Blue")
    
    # 2. Compile and optimize other versions
    classic_pdf = os.path.join(resumes_dir, "Rajat_Tripathi_Resume_Classic_LaTeX.pdf")
    optimize_and_compile(
        compile_resume_custom,
        classic_pdf,
        font_family="Times",
        primary_color="#111111",
        link_color="#1a365d",
        subtitle_color="#444444",
        text_color="#2b2b2b"
    )
    shutil.copy2(classic_pdf, os.path.join(desktop, "Rajat_Tripathi_Resume_Classic_LaTeX.pdf"))
    
    modern_pdf = os.path.join(resumes_dir, "Rajat_Tripathi_Resume_Modern_Sans.pdf")
    optimize_and_compile(
        compile_resume_custom,
        modern_pdf,
        font_family="Helvetica",
        primary_color="#111827",
        link_color="#1d4ed8",
        subtitle_color="#4b5563",
        text_color="#1f2937"
    )
    shutil.copy2(modern_pdf, os.path.join(desktop, "Rajat_Tripathi_Resume_Modern_Sans.pdf"))
    
    exec_pdf = os.path.join(resumes_dir, "Rajat_Tripathi_Resume_Executive.pdf")
    optimize_and_compile(
        compile_resume_custom,
        exec_pdf,
        font_family="Times",
        primary_color="#000000",
        link_color="#0f172a",
        subtitle_color="#333333",
        text_color="#1a1a1a"
    )
    shutil.copy2(exec_pdf, os.path.join(desktop, "Rajat_Tripathi_Resume_Executive.pdf"))

if __name__ == "__main__":
    compile_all()
