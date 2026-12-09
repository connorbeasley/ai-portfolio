# Setup Questionnaire

Read this when I type `setup`. Ask ALL questions below in one message so I can answer everything at once. These configure the site, not a specific project. Project content comes later through the content track.

---

### Q1: Site title and headline
- Placeholders: `{{SITE_TITLE}}`, `{{HEADLINE}}`
- File: `_config/owner.md` ("Identity")
- Example: "Connor Beasley, AI Portfolio" / "Business student building practical AI tools"

### Q2: School, major, graduation date, location (optional)
- Placeholders: `{{SCHOOL}}`, `{{MAJOR}}`, `{{GRAD_DATE}}`, `{{LOCATION}}`, `{{DEGREE_LINE}}`
- File: `_config/owner.md` ("Identity", "Education")
- Derive `{{DEGREE_LINE}}` from the answer (format: "Degree in Major, School Name, Month Year").

### Q3: Contact links
- Placeholders: `{{EMAIL}}`, `{{LINKEDIN_URL}}`, `{{PHONE}}`, `{{OTHER_LINK}}`
- File: `_config/owner.md` ("Links")
- Note: phone and other link are optional. Remind me the site is public before I add a phone number.

### Q4: About me facts (short answers are fine)
- Placeholders: `{{ABOUT_ONE_LINER}}`, `{{ABOUT_WHY_AI}}`, `{{ABOUT_WORK_GOAL}}`, `{{ABOUT_PERSONAL}}`, `{{CAREER_GOAL}}`
- File: `_config/owner.md` ("About Me", "Career Goal")
- Note: facts only. Stage 05 writes the actual page copy and shows it to me for edits.

### Q5: Coursework and honors
- Placeholders: `{{COURSEWORK}}`, `{{HONORS}}`
- File: `_config/owner.md` ("Education")

### Q6: Resume
- Placeholders: `{{RESUME_FILE}}`, `{{RESUME_DATE}}`, `{{RESUME_HIGHLIGHTS}}`, `{{RESUME_EXPERIENCE}}`
- File: `_config/owner.md` ("Resume")
- Ask me to put the PDF in `workspace/content/raw/_site/`. Copy it to `static/files/` with a clean name like `connor-beasley-resume.pdf`.
- If I paste the resume text instead, pull the highlights and experience lines from it and show them to me to confirm.

### Q7: Headshot (optional)
- Placeholder: `{{HEADSHOT_FILE}}`
- File: `_config/owner.md` ("Identity")
- If yes, I put it in `workspace/content/raw/_site/`. Copy it to `static/img/owner/`. If no, the About page uses no photo.

### Q8: Skills not shown by any project
- File: `content/skills-registry.md`
- Example: Excel, SQL, Tableau, public speaking. Add each as a new row with the next free id and `Source: me`.

---

## After answers

1. Replace every placeholder in `_config/owner.md`. Delete optional rows I left blank.
2. Add Q8 skills to `content/skills-registry.md`.
3. Search `_config/` for any `{{` left. If any remain, list them and ask.
4. Show me the finished `owner.md` "Identity" and "Links" tables to confirm.
5. Tell me: "Setup done. Next: `build 01`, or `content monopoly-assistant` to start project content."
