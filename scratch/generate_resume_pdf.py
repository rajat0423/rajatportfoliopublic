import os
import shutil
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def compile_resume(filename, font_family="Times", primary_color="#111111", link_color="#1a365d", subtitle_color="#444444", text_color="#2b2b2b"):
    # Page setup: Standard margins (0.5 in) yields 540pt printable width.
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()
    
    # Set up fonts and custom metrics based on family to fit exactly 1 page
    if font_family == "Times":
        bold_font = "Times-Bold"
        reg_font = "Times-Roman"
        italic_font = "Times-Italic"
        
        # Spacing math for Times (serif is more compact, can use slightly larger sizes)
        name_size, name_leading = 21, 24
        contact_size, contact_leading = 9.0, 12.5
        summary_size, summary_leading = 9.2, 13.5
        bullet_size, bullet_leading, bullet_spaceAfter = 8.8, 12.5, 1.8
        heading_size, heading_leading = 9.2, 12.5
        skills_size, skills_leading = 8.8, 12.5
        section_header_size = 10.5
        sec_header_top, sec_header_bottom = 6, 2.5
        spacer_size = 3
    else:
        bold_font = "Helvetica-Bold"
        reg_font = "Helvetica"
        italic_font = "Helvetica-Oblique"
        
        # Spacing math for Helvetica (sans-serif has wider metrics, needs slightly smaller sizes to stay on 1 page)
        name_size, name_leading = 19, 22
        contact_size, contact_leading = 8.6, 11.5
        summary_size, summary_leading = 8.8, 12.0
        bullet_size, bullet_leading, bullet_spaceAfter = 8.3, 11.2, 1.0
        heading_size, heading_leading = 8.8, 11.5
        skills_size, skills_leading = 8.3, 11.2
        section_header_size = 9.8
        sec_header_top, sec_header_bottom = 4.5, 2.0
        spacer_size = 2

    # Scaled sizes to occupy the complete page beautifully
    name_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName=bold_font,
        fontSize=name_size,
        leading=name_leading,
        alignment=1, # Centered
        textColor=colors.HexColor(primary_color)
    )

    contact_style = ParagraphStyle(
        'DocContact',
        parent=styles['Normal'],
        fontName=reg_font,
        fontSize=contact_size,
        leading=contact_leading,
        alignment=1, # Centered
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
        alignment=2, # Right aligned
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

    # 1. HEADER SECTION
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

    # Clean, subtle divider line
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
    
    # Project 1: AI LMS
    add_split_row(
        f'<b>AI LMS &mdash; Interactive Learning Platform</b>  &bull;  <a href="https://github.com/rajat0423/AI-LMS"><font color="{link_color}"><i>Codebase</i></font></a>  &bull;  <a href="https://aaoseekhe.live"><font color="{link_color}"><i>aaoseekhe.live</i></font></a>', 
        'FastAPI, React, SQLite, Google OAuth'
    )
    story.append(Paragraph("&bull; Developed a full-stack learning management system using a React frontend on Vercel and a containerized Python/FastAPI backend on Render.", bullet_style))
    story.append(Paragraph("&bull; Engineered automated database seeding and migration scripts for SQLite, eliminating local environment synchronization overhead.", bullet_style))
    story.append(Paragraph("&bull; Implemented secure Google OAuth 2.0 authentication and custom FastAPI rate-limiting middleware to prevent API abuse.", bullet_style))
    story.append(Spacer(1, spacer_size))

    # Project 2: AcuMedic
    add_split_row(
        f'<b>AcuMedic &mdash; Smart Healthcare Web Application</b>  &bull;  <a href="https://github.com/rajat0423/AcuMedic-Application"><font color="{link_color}"><i>Codebase</i></font></a>  &bull;  <a href="https://acu-medic-application-jcbx.vercel.app/"><font color="{link_color}"><i>acu-medic.live</i></font></a>', 
        'TypeScript, React.js, Tailwind, Vite'
    )
    story.append(Paragraph("&bull; Created a responsive healthcare portal featuring interactive symptom triage, patient/doctor dashboards, and appointment booking.", bullet_style))
    story.append(Paragraph("&bull; Styled interfaces with Tailwind CSS and React hooks, maintaining unified responsive layouts and dark-mode themes across all viewports.", bullet_style))
    story.append(Paragraph("&bull; Optimized database queries and component rendering, improving initial page loads and virtualized medical log rendering.", bullet_style))
    story.append(Spacer(1, spacer_size))

    # Project 3: Student Report Card Analyzer
    add_split_row(
        f'<b>Student Report Card Predictor & Analyzer</b>  &bull;  <a href="https://github.com/rajat0423/Student-Report-Card-Analyzer"><font color="{link_color}"><i>Codebase</i></font></a>', 
        'Python, Streamlit, Pandas, Plotly'
    )
    story.append(Paragraph("&bull; Designed an analytical dashboard in Python and Streamlit to analyze academic performance trends, calculate GPAs, and visualize statistics.", bullet_style))
    story.append(Paragraph("&bull; Integrated Pandas and Plotly utilities to generate dynamic charts and reports, enabling professors to flag students requiring academic support.", bullet_style))
    story.append(Spacer(1, spacer_size))

    # Project 4: AI-Rasoi
    add_split_row(
        f'<b>AI-Rasoi &mdash; Intelligent Recipe Search Engine</b>  &bull;  <a href="https://github.com/rajat0423/AI-Recipe-Generator"><font color="{link_color}"><i>Codebase</i></font></a>  &bull;  <a href="https://ai-rasoi-application-6ljoaafoz.vercel.app/"><font color="{link_color}"><i>ai-rasoi.live</i></font></a>', 
        'TypeScript, React.js, Tailwind, Vite'
    )
    story.append(Paragraph("&bull; Built a recipe discovery application featuring multi-ingredient filtering, dietary preference sorting, and responsive card-based interfaces.", bullet_style))
    story.append(Paragraph("&bull; Developed debounced search hooks and fluid CSS animations to provide instantaneous visual feedback during queries.", bullet_style))
    story.append(Spacer(1, spacer_size))

    # Project 5: BloodBank
    add_split_row(
        f'<b>BloodBank Management Console</b>  &bull;  <a href="https://github.com/rajat0423/bloodbankmanagement"><font color="{link_color}"><i>Codebase</i></font></a>', 
        'HTML5, CSS3, JavaScript, Custom Auth'
    )
    story.append(Paragraph("&bull; Designed a role-based console (Donors, Hospitals, Admins) utilizing custom session management and vanilla JavaScript for quick updates.", bullet_style))
    story.append(Spacer(1, spacer_size))

    # 6. EXPERIENCE & RESPONSIBILITY SECTION
    add_section_header("POSITIONS OF RESPONSIBILITY")
    
    # T&P Cell
    add_split_row(
        '<b>Deputy Co-ordinator</b> &mdash; Training & Placement (T&P) Cell, REC Banda',
        '2024 - Present'
    )
    story.append(Paragraph("&bull; Co-coordinated campus placement drives, company outreach schedules, student training bootcamps, and mock interviews.", bullet_style))
    story.append(Paragraph("&bull; Handled verified candidate datasets for over 200 students, ensuring precise record management and quick retrieval for recruiters.", bullet_style))
    story.append(Spacer(1, spacer_size))

    # Web Club
    add_split_row(
        '<b>Co-ordinator</b> &mdash; Web Development Club, REC Banda',
        '2024 - Present'
    )
    story.append(Paragraph("&bull; Conducted weekly technical sessions on programming languages (C, Python, JavaScript) for over 100 first-year students.", bullet_style))
    story.append(Paragraph("&bull; Organized coding challenges and hackathons, authoring problem statements and designing automated test suites.", bullet_style))

    # Build the document
    doc.build(story)
    print(f"[SUCCESS] Compiled: {filename}")

def compile_all():
    desktop = "C:/Users/rajat/OneDrive/Desktop"
    
    # Define versions to build
    versions = [
        {
            "filename": os.path.join(desktop, "Rajat_Tripathi_Resume_Classic_LaTeX.pdf"),
            "font_family": "Times",
            "primary_color": "#111111",
            "link_color": "#1a365d", # Premium deep navy
            "subtitle_color": "#444444",
            "text_color": "#2b2b2b"
        },
        {
            "filename": os.path.join(desktop, "Rajat_Tripathi_Resume_Modern_Sans.pdf"),
            "font_family": "Helvetica",
            "primary_color": "#111827", # Slate black
            "link_color": "#1d4ed8", # Professional SDE blue
            "subtitle_color": "#4b5563",
            "text_color": "#1f2937"
        },
        {
            "filename": os.path.join(desktop, "Rajat_Tripathi_Resume_Executive.pdf"),
            "font_family": "Times",
            "primary_color": "#000000", # Crisp pure black
            "link_color": "#0f172a", # Charcoal/Slate link
            "subtitle_color": "#333333",
            "text_color": "#1a1a1a"
        }
    ]

    for v in versions:
        compile_resume(
            filename=v["filename"],
            font_family=v["font_family"],
            primary_color=v["primary_color"],
            link_color=v["link_color"],
            subtitle_color=v["subtitle_color"],
            text_color=v["text_color"]
        )

    # Copy the default version
    default_src = os.path.join(desktop, "Rajat_Tripathi_Resume_Classic_LaTeX.pdf")
    default_dst = os.path.join(desktop, "Rajat_Tripathi_Resume.pdf")
    shutil.copy2(default_src, default_dst)
    print(f"[COPY SUCCESS] Copied Classic LaTeX to default resume path: {default_dst}")

if __name__ == "__main__":
    compile_all()
