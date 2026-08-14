import os
import re
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def create_resume():
    pdf_path = "assets/docs/Nikhil_CS_CV.pdf"
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=32,
        bottomMargin=32
    )

    styles = getSampleStyleSheet()

    # Custom styles tailored for single-page layout matching authentic CV
    title_style = ParagraphStyle(
        'MainTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=22,
        leading=25,
        textColor=colors.HexColor("#1A1A1A"),
        spaceAfter=2
    )
    
    subtitle_style = ParagraphStyle(
        'Subtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=12,
        leading=15,
        textColor=colors.HexColor("#4A4A4A"),
        spaceAfter=5
    )

    contact_style = ParagraphStyle(
        'Contact',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor("#333333"),
        spaceAfter=3
    )

    links_style = ParagraphStyle(
        'Links',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor("#1A56DB"),
        spaceAfter=6
    )

    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor("#2B2B2B"),
        spaceAfter=4
    )

    section_heading = ParagraphStyle(
        'SectionHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=12.5,
        textColor=colors.HexColor("#111111"),
        spaceBefore=5,
        spaceAfter=2,
        textTransform='uppercase'
    )

    item_title = ParagraphStyle(
        'ItemTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor("#111111"),
        spaceBefore=3,
        spaceAfter=1
    )

    date_style = ParagraphStyle(
        'DateStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8,
        leading=10,
        textColor=colors.HexColor("#666666"),
        spaceAfter=2
    )

    bullet_style = ParagraphStyle(
        'Bullet',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor("#333333"),
        leftIndent=10,
        spaceAfter=1.5
    )

    skills_style = ParagraphStyle(
        'Skills',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor("#2B2B2B"),
        spaceAfter=3
    )

    story = []

    # Header
    story.append(Paragraph("<b>NIKHIL CS</b>", title_style))
    story.append(Paragraph("Python Full Stack Developer", subtitle_style))
    story.append(Paragraph("Chirackal House, Pothanicadu, Ernakulam, Kerala 686671 &nbsp;|&nbsp; +91-7907582224 &nbsp;|&nbsp; <a href=\"mailto:nikhilcs526@gmail.com\" color=\"#1A56DB\"><u>nikhilcs526@gmail.com</u></a> &nbsp;|&nbsp; Open to Remote", contact_style))
    story.append(Paragraph("<a href=\"https://linkedin.com\" color=\"#1A56DB\"><u>LinkedIn</u></a> &nbsp;|&nbsp; <a href=\"https://github.com/nikhil2224\" color=\"#1A56DB\"><u>GitHub (nikhil2224)</u></a> &nbsp;|&nbsp; <a href=\"https://portfolio-omega-nine-cbq1g21ipj.vercel.app/\" color=\"#1A56DB\"><u>Portfolio</u></a>", links_style))
    
    story.append(HRFlowable(width="100%", thickness=0.6, color=colors.HexColor("#CCCCCC"), spaceBefore=1, spaceAfter=5))

    # Summary
    summary_text = ("Python Full Stack Developer with hands-on experience designing, developing, and deploying web applications. "
                    "Comfortable building responsive front-end interfaces and scalable back-end systems with modern frameworks. "
                    "Transitioned into software development through a structured full-stack training program after completing a B.Com "
                    "in Computer Applications, and has since shipped several live projects independently. Strong problem-solver with a "
                    "collaborative mindset, clean coding habits, and a fast learning curve.")
    story.append(Paragraph(summary_text, body_style))

    # Experience
    story.append(Paragraph("<b>EXPERIENCE</b>", section_heading))
    story.append(HRFlowable(width="100%", thickness=0.4, color=colors.HexColor("#DDDDDD"), spaceBefore=0, spaceAfter=3))
    story.append(Paragraph("<b>Python Full Stack Developer Intern</b> &bull; Techolas Technologies &bull; Cochin, India", item_title))
    story.append(Paragraph("May 2025 – Mar 2026", date_style))
    story.append(Paragraph("&bull; Developed and maintained web applications using Python and Django", bullet_style))
    story.append(Paragraph("&bull; Designed responsive user interfaces using HTML5, CSS3, and Bootstrap", bullet_style))
    story.append(Paragraph("&bull; Collaborated with team members in an agile development environment", bullet_style))

    # Education
    story.append(Paragraph("<b>EDUCATION</b>", section_heading))
    story.append(HRFlowable(width="100%", thickness=0.4, color=colors.HexColor("#DDDDDD"), spaceBefore=0, spaceAfter=3))
    story.append(Paragraph("<b>B.Com in Computer Applications</b> — Indira Gandhi College of Arts and Science, Nellikuzhi, MG University", item_title))
    story.append(Paragraph("Jul 2022 – Apr 2025", date_style))
    story.append(Paragraph("<b>Higher Secondary</b> — GHSS Chathamattom", item_title))
    story.append(Paragraph("2019 – 2021", date_style))

    # Training
    story.append(Paragraph("<b>TRAINING</b>", section_heading))
    story.append(HRFlowable(width="100%", thickness=0.4, color=colors.HexColor("#DDDDDD"), spaceBefore=0, spaceAfter=3))
    story.append(Paragraph("<b>Python Full Stack Development — 6-Month Trainee Internship & Course</b>", item_title))
    story.append(Paragraph("Techolas Technologies Private Limited &bull; Completed Mar 2026", date_style))

    # Projects
    story.append(Paragraph("<b>PROJECTS</b>", section_heading))
    story.append(HRFlowable(width="100%", thickness=0.4, color=colors.HexColor("#DDDDDD"), spaceBefore=0, spaceAfter=3))
    
    story.append(Paragraph("<b><a href=\"https://noria-perfume.vercel.app/\" color=\"#111111\">Noria Perfume — E-commerce Website</a></b> &nbsp; <a href=\"https://noria-perfume.vercel.app/\" color=\"#1A56DB\"><u>[Live Demo ↗]</u></a>", item_title))
    story.append(Paragraph("&bull; Built a modern, responsive perfume e-commerce site with a premium product showcase and detailed product information", bullet_style))
    story.append(Paragraph("&bull; Implemented smooth animations and an interactive UI", bullet_style))
    story.append(Paragraph("&bull; Deployed and hosted on Vercel with responsive layouts for a consistent experience across screen sizes", bullet_style))

    story.append(Paragraph("<b><a href=\"https://vividhut.com/\" color=\"#111111\">Vividhut — Corporate Technology Website</a></b> &nbsp; <a href=\"https://vividhut.com/\" color=\"#1A56DB\"><u>[Live Demo ↗]</u></a>", item_title))
    story.append(Paragraph("&bull; Built a responsive corporate website with a modern UI using Next.js, TypeScript, and Tailwind CSS", bullet_style))
    story.append(Paragraph("&bull; Presented media production, digital marketing, and AI content creation services", bullet_style))
    story.append(Paragraph("&bull; Organized service-focused sections to present company offerings clearly", bullet_style))

    story.append(Paragraph("<b><a href=\"https://hotel-booking-ashy-two.vercel.app/\" color=\"#111111\">Royal Hotel Website</a></b> &nbsp; <a href=\"https://hotel-booking-ashy-two.vercel.app/\" color=\"#1A56DB\"><u>[Live Demo ↗]</u></a>", item_title))
    story.append(Paragraph("&bull; Developed a Flask-based dynamic hotel website using Jinja templates", bullet_style))
    story.append(Paragraph("&bull; Built room booking and management functionality", bullet_style))
    story.append(Paragraph("&bull; Created structured hotel and room information pages using dynamic Flask templates", bullet_style))

    # Skills
    story.append(Paragraph("<b>SKILLS</b>", section_heading))
    story.append(HRFlowable(width="100%", thickness=0.4, color=colors.HexColor("#DDDDDD"), spaceBefore=0, spaceAfter=3))
    story.append(Paragraph("<b>Technical:</b> HTML5, CSS3, JavaScript, TypeScript, React.js, Next.js, Tailwind CSS, Bootstrap 5, Python, Django, Flask, REST APIs, Node.js, MySQL, SQL, MongoDB, Git, GitHub", skills_style))
    story.append(Paragraph("<b>Soft Skills:</b> Team Collaboration, Communication, Time Management, Adaptability, Quick Learner, Attention to Detail", skills_style))
    story.append(Paragraph("<b>Languages:</b> English, Malayalam, German (Basic)", skills_style))

    doc.build(story)
    print("CV PDF created successfully at " + pdf_path)

if __name__ == "__main__":
    os.makedirs("assets/docs", exist_ok=True)
    create_resume()
