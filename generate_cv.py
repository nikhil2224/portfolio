import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def create_resume():
    doc = SimpleDocTemplate(
        "assets/docs/Nikhil_CS_CV.pdf",
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'MainTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=colors.HexColor("#1A1A1A")
    )
    
    subtitle_style = ParagraphStyle(
        'Subtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=13,
        leading=16,
        textColor=colors.HexColor("#4A4A4A"),
        spaceAfter=6
    )

    contact_style = ParagraphStyle(
        'Contact',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13,
        textColor=colors.HexColor("#333333"),
        spaceAfter=4
    )

    links_style = ParagraphStyle(
        'Links',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13,
        textColor=colors.HexColor("#1A56DB"),
        spaceAfter=12
    )

    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor("#2B2B2B"),
        spaceAfter=8
    )

    section_heading = ParagraphStyle(
        'SectionHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=14,
        textColor=colors.HexColor("#111111"),
        spaceBefore=8,
        spaceAfter=3,
        textTransform='uppercase'
    )

    item_title = ParagraphStyle(
        'ItemTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=13,
        textColor=colors.HexColor("#111111"),
        spaceBefore=4,
        spaceAfter=1
    )

    date_style = ParagraphStyle(
        'DateStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor("#666666"),
        spaceAfter=3
    )

    bullet_style = ParagraphStyle(
        'Bullet',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12.5,
        textColor=colors.HexColor("#333333"),
        leftIndent=12,
        spaceAfter=2
    )

    story = []

    # Header
    story.append(Paragraph("<b>NIKHIL CS</b>", title_style))
    story.append(Paragraph("Python Full Stack Developer", subtitle_style))
    story.append(Paragraph("Chirackal House, Pothanicadu, Ernakulam, Kerala 686671 &nbsp;|&nbsp; +91-7907582224 &nbsp;|&nbsp; nikhilcs526@gmail.com &nbsp;|&nbsp; Open to Remote", contact_style))
    story.append(Paragraph("<u>LinkedIn</u> &nbsp;|&nbsp; <u>GitHub</u> &nbsp;|&nbsp; <u>Portfolio</u>", links_style))
    
    story.append(HRFlowable(width="100%", thickness=0.75, color=colors.HexColor("#CCCCCC"), spaceBefore=0, spaceAfter=10))

    # Summary
    summary_text = ("Python Full Stack Developer with hands-on experience designing, developing, and deploying web applications. "
                    "Comfortable building responsive front-end interfaces and scalable back-end systems with modern frameworks. "
                    "Transitioned into software development through a structured full-stack training program after completing a B.Com "
                    "in Computer Applications, and has since shipped several live projects independently. Strong problem-solver with a "
                    "collaborative mindset, clean coding habits, and a fast learning curve.")
    story.append(Paragraph(summary_text, body_style))
    story.append(Spacer(1, 4))

    # Experience
    story.append(Paragraph("<b>EXPERIENCE</b>", section_heading))
    story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#DDDDDD"), spaceBefore=0, spaceAfter=4))
    story.append(Paragraph("<b>Python Full Stack Developer Intern</b> &bull; Techolas Technologies &bull; Cochin, India", item_title))
    story.append(Paragraph("May 2025 – Mar 2026", date_style))
    story.append(Paragraph("&bull; Developed and maintained web applications using Python and Django", bullet_style))
    story.append(Paragraph("&bull; Designed responsive user interfaces using HTML5, CSS3, and Bootstrap", bullet_style))
    story.append(Paragraph("&bull; Collaborated with team members in an agile development environment", bullet_style))
    story.append(Spacer(1, 4))

    # Education
    story.append(Paragraph("<b>EDUCATION</b>", section_heading))
    story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#DDDDDD"), spaceBefore=0, spaceAfter=4))
    story.append(Paragraph("<b>B.Com in Computer Applications</b> — Indira Gandhi College of Arts and Science, Nellikuzhi, MG University", item_title))
    story.append(Paragraph("Jul 2022 – Apr 2025", date_style))
    story.append(Paragraph("<b>Higher Secondary</b> — GHSS Chathamattom", item_title))
    story.append(Paragraph("2019 – 2021", date_style))
    story.append(Spacer(1, 4))

    # Training
    story.append(Paragraph("<b>TRAINING</b>", section_heading))
    story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#DDDDDD"), spaceBefore=0, spaceAfter=4))
    story.append(Paragraph("<b>Python Full Stack Development — 6-Month Trainee Internship & Course</b>", item_title))
    story.append(Paragraph("Techolas Technologies Private Limited &bull; Completed Mar 2026", date_style))
    story.append(Spacer(1, 4))

    # Projects
    story.append(Paragraph("<b>PROJECTS</b>", section_heading))
    story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#DDDDDD"), spaceBefore=0, spaceAfter=4))
    
    story.append(Paragraph("<b>Noria Perfume — E-commerce Website</b>", item_title))
    story.append(Paragraph("&bull; Built a modern, responsive perfume e-commerce site with a premium product showcase and detailed product information", bullet_style))
    story.append(Paragraph("&bull; Implemented smooth animations and an interactive UI", bullet_style))
    story.append(Paragraph("&bull; Deployed and hosted on Vercel with responsive layouts for a consistent experience across screen sizes", bullet_style))
    story.append(Spacer(1, 2))

    story.append(Paragraph("<b>Vividhut — Corporate Technology Website</b>", item_title))
    story.append(Paragraph("&bull; Built a responsive corporate website with a modern UI using Next.js, TypeScript, and Tailwind CSS", bullet_style))
    story.append(Paragraph("&bull; Presented media production, digital marketing, and AI content creation services", bullet_style))
    story.append(Paragraph("&bull; Organized service-focused sections to present company offerings clearly", bullet_style))
    story.append(Spacer(1, 2))

    story.append(Paragraph("<b>Royal Hotel Website</b>", item_title))
    story.append(Paragraph("&bull; Developed a Flask-based dynamic hotel website using Jinja templates", bullet_style))
    story.append(Paragraph("&bull; Built room booking and management functionality", bullet_style))
    story.append(Paragraph("&bull; Created structured hotel and room information pages using dynamic Flask templates", bullet_style))
    story.append(Spacer(1, 4))

    # Skills
    story.append(Paragraph("<b>SKILLS</b>", section_heading))
    story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#DDDDDD"), spaceBefore=0, spaceAfter=4))
    story.append(Paragraph("<b>Technical:</b> HTML5, CSS3, JavaScript, TypeScript, React.js, Next.js, Tailwind CSS, Bootstrap 5, Python, Django, Flask, REST APIs, Node.js, MySQL, SQL, MongoDB, Git, GitHub", body_style))
    story.append(Paragraph("<b>Soft Skills:</b> Team Collaboration, Communication, Time Management, Adaptability, Quick Learner, Attention to Detail", body_style))
    story.append(Paragraph("<b>Languages:</b> English, Malayalam, German (Basic)", body_style))

    doc.build(story)
    print("CV PDF created successfully at assets/docs/Nikhil_CS_CV.pdf")

if __name__ == "__main__":
    os.makedirs("assets/docs", exist_ok=True)
    create_resume()
