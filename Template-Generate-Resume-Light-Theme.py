from weasyprint import HTML

# 1. Prepare data with Lorem Ipsum text
translations = {
    "en": {
        "lang_code": "en",
        "job_title": "Lorem Ipsum Developer",
        "contact_title": "Contact",
        "skills_title": "Skills",
        "about_title": "About Me",
        "about_p1": 'Lorem ipsum dolor sit amet, <span class="highlight">consectetur adipiscing</span> elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.',
        "about_p2": 'Duis aute irure dolor in reprehenderit in <span class="highlight">voluptate velit</span> esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.',
        "featured_title": "Featured Projects",
        "project_role": "Lorem Ipsum Role & Lead Designer",
        "project_li1": "At vero eos et accusamus et iusto odio dignissimos ducimus qui blanditiis praesentium.",
        "project_li2": "Et harum quidem rerum facilis est et expedita distinctio nam libero tempore.",
        "project_li3": "Temporibus autem quibusdam et aut officiis debitis aut rerum necessitatibus saepe eveniet.",
        "portfolio_title": "Creative Portfolio",
        "portfolio_desc": 'Itaque earum rerum hic tenetur a sapiente delectus, ut aut reiciendis <span class="highlight">voluptatibus maiores</span> alias consequatur aut perferendis doloribus asperiores repellat.',
        "education_title": "Education",
        "graduated_text": "Graduated 2020-2021",
        "footer_quote": '"Neque porro quisquam est qui dolorem ipsum quia dolor sit amet, consectetur, adipisci velit."',
        "output_filename": "Resume_Light_Lorem_Ipsum_EN.pdf",
    },
    "id": {
        "lang_code": "id",
        "job_title": "Pengembang Lorem Ipsum",
        "contact_title": "Kontak",
        "skills_title": "Keahlian",
        "about_title": "Tentang Saya",
        "about_p1": 'Sed ut perspiciatis unde omnis iste natus error sit <span class="highlight">voluptatem accusantium</span> doloremque laudantium, totam rem aperiam, eaque ipsa quae ab illo inventore veritatis et quasi architecto beatae vitae dicta sunt explicabo.',
        "about_p2": 'Nemo enim ipsam voluptatem quia voluptas sit aspernatur aut odit aut fugit, sed quia <span class="highlight">consequuntur magni</span> dolores eos qui ratione voluptatem sequi nesciunt.',
        "featured_title": "Proyek Unggulan",
        "project_role": "Peran Lorem Ipsum & Desainer Utama",
        "project_li1": "Ut enim ad minima veniam, quis nostrum exercitationem ullam corporis suscipit laboriosam.",
        "project_li2": "Quis autem vel eum iure reprehenderit qui in ea voluptate velit esse quam nihil molestiae.",
        "project_li3": "Illum qui dolorem eum fugiat quo voluptas nulla pariatur at vero eos et accusamus.",
        "portfolio_title": "Portofolio Kreatif",
        "portfolio_desc": 'Nam libero tempore, cum soluta nobis est eligendi optio cumque nihil impedit <span class="highlight">quo minus id</span> quod maxime placeat facere possimus, omnis voluptas assumenda est.',
        "education_title": "Pendidikan",
        "graduated_text": "Lulus 2020-2021",
        "footer_quote": '"Quis autem vel eum iure reprehenderit qui in ea voluptate velit esse quam nihil molestiae."',
        "output_filename": "Resume_Light_Lorem_Ipsum_ID.pdf",
    },
}

# 2. HTML template with {{key}} placeholders
base_html_template = """
<!DOCTYPE html>
<html lang="{{lang_code}}">
<head>
    <meta charset="UTF-8">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=Lora:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
    <style>
        @page { size: A4; margin: 0; }
        html, body { margin: 0; padding: 0; height: 100%; background-color: #ffffff; font-family: 'Inter', sans-serif; color: #1e293b; }
        .container { display: table; width: 100%; height: 297mm; border-collapse: collapse; }
        .sidebar { display: table-cell; width: 33%; background-color: #f1f5f9; padding: 55px 25px; vertical-align: top; height: 100%; border-right: 2px solid #cbd5e1; }
        .main-content { display: table-cell; width: 67%; padding: 55px 40px; vertical-align: top; background-color: #ffffff; height: 100%; }
        a { text-decoration: none; color: inherit; display: block; }
        a:hover { color: #0284c7; }
        .name { font-family: 'Inter', sans-serif; font-size: 26pt; font-weight: 800; line-height: 1.1; margin-bottom: 10pt; color: #0284c7; text-transform: uppercase; letter-spacing: -0.5px; }
        .job-title { font-size: 10pt; font-weight: 600; color: #475569; letter-spacing: 2px; margin-bottom: 35pt; border-bottom: 2.5px solid #0284c7; padding-bottom: 10pt; display: inline-block; text-transform: uppercase; }
        h2 { font-family: 'Inter', sans-serif; font-size: 13pt; font-weight: 700; text-transform: uppercase; color: #0284c7; margin-top: 25pt; margin-bottom: 15pt; letter-spacing: 1.5px; }
        .contact-item { font-size: 8.5pt; margin-bottom: 14pt; color: #1e293b; }
        .contact-label { font-weight: 700; color: #0284c7; display: block; margin-bottom: 3pt; text-transform: uppercase; font-size: 7.5pt; }
        .skill-tag { background: #e2e8f0; border: 1px solid #94a3b8; padding: 5pt 10pt; border-radius: 6px; display: inline-block; margin: 3pt; font-size: 8.5pt; font-weight: 700; color: #0f172a; }
        .summary-box { font-family: 'Lora', serif; font-size: 10.5pt; color: #334155; text-align: justify; margin-bottom: 25pt; line-height: 1.6; }
        .highlight { color: #0284c7; font-weight: 700; font-family: 'Inter', sans-serif; }
        .project-header { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 6pt; }
        .project-name { font-size: 13pt; font-weight: 800; color: #0f172a; }
        .project-link { font-size: 9pt; color: #0284c7; font-weight: 700; text-decoration: underline; display: inline; }
        .project-role { font-size: 9.5pt; font-weight: 600; font-style: italic; color: #475569; margin-bottom: 12pt; }
        ul { padding-left: 15pt; margin: 0; }
        li { font-size: 10pt; margin-bottom: 7pt; color: #334155; line-height: 1.5; }
        .footer { margin-top: 50pt; font-size: 9pt; color: #64748b; font-style: italic; text-align: center; border-top: 2px solid #cbd5e1; padding-top: 20pt; font-family: 'Lora', serif; }
    </style>
</head>
<body>
    <div class="container">
        <div class="sidebar">
            <div class="name">John<br>Doe</div>
            <div class="job-title">{{job_title}}</div>
            
            <h2>{{contact_title}}</h2>
            <div class="contact-item">
                <span class="contact-label">Email</span>
                <a href="mailto:johndoe@example.com">johndoe@example.com</a>
            </div>
            <div class="contact-item">
                <span class="contact-label">Phone</span>
                <a href="tel:+1234567890">+1 234 567 890</a>
            </div>
            <div class="contact-item">
                <span class="contact-label">Website</span>
                <a href="https://johndoe.com">johndoe.com</a>
            </div>
            <div class="contact-item">
                <span class="contact-label">LinkedIn</span>
                <a href="https://linkedin.com/in/johndoe">in/johndoe</a>
            </div>
            <div class="contact-item">
                <span class="contact-label">GitHub</span>
                <a href="https://github.com/johndoe">github.com/johndoe</a>
            </div>

            <h2>{{skills_title}}</h2>
            <div>
                <div class="skill-tag">Skill 1</div>
                <div class="skill-tag">Skill 2</div>
                <div class="skill-tag">Skill 3</div>
                <div class="skill-tag">Skill 4</div>
                <div class="skill-tag">Skill 5</div>
                <div class="skill-tag">Skill 6</div>
                <div class="skill-tag">Skill 7</div>
                <div class="skill-tag">Skill 8</div>
            </div>
        </div>
        
        <div class="main-content">
            <h2>{{about_title}}</h2>
            <div class="summary-box">
                <p>{{about_p1}}</p>
                <p>{{about_p2}}</p>
            </div>

            <h2>{{featured_title}}</h2>
            <div style="margin-bottom: 30pt;">
                <div class="project-header">
                    <span class="project-name">Project Name</span>
                    <a href="https://project.url" class="project-link">project.url</a>
                </div>
                <div class="project-role">{{project_role}}</div>
                <ul>
                    <li>{{project_li1}}</li>
                    <li>{{project_li2}}</li>
                    <li>{{project_li3}}</li>
                </ul>
            </div>

            <h2>{{portfolio_title}}</h2>
            <div class="summary-box">
                <p>{{portfolio_desc}}</p>
            </div>

            <h2>{{education_title}}</h2>
            <div class="summary-box" style="margin-bottom: 0;">
                <p><strong style="font-family: 'Inter', sans-serif; color: #0f172a;">University Name</strong><br><span style="color: #475569; font-style: normal;">{{graduated_text}}</span></p>
            </div>

            <div class="footer">
                {{footer_quote}}
            </div>
        </div>
    </div>
</body>
</html>
"""

# 3. Execute PDF generation
for lang, data in translations.items():
    content = base_html_template
    for key, value in data.items():
        content = content.replace(f"{{{{{key}}}}}", str(value))

    filename = data["output_filename"]
    print(f"Processing: {filename}...")
    HTML(string=content).write_pdf(filename)

print("Successfully generated 2 Resume versions.")
