# Home and About Spec

## Home (`/`, name `index`)

Goal: in 10 seconds a visitor knows who I am, what I build, and where to click. In the interview, this is the first screen.

Sections, top to bottom:

1. **Hero** (dark, full width)
   - Small mono label: "AI PORTFOLIO"
   - My name as the largest text on the site
   - Headline from `owner.md`
   - One sentence: what this site is ("Projects from my AI course: chatbots, agents, automations, machine learning, and the Django apps that tie them together." Adjust the list to match the categories that actually have published projects.)
   - Buttons: "View projects" (primary) and "Resume" (outline)

2. **Featured projects** (light)
   - h2 "Featured projects"
   - Up to 3 project cards (same card component as the Projects page)
   - Link: "See all projects"

3. **What I work with** (light alt background)
   - h2 "What I work with"
   - Up to 12 skill chips, chosen as the skills used by the most published projects (count `projects`), each linking to `/skills/#<slug>`
   - Link: "All skills"

4. **Call to action** (dark band)
   - One line: "Want to talk about any of these projects?"
   - Buttons: "Contact me" and "About me"

The view passes `featured_projects` and `top_skills`. Count skills with `annotate(Count('projects', filter=Q(projects__is_published=True)))`, then order by that count, then name. Add a one-line comment explaining the query.

## About (`/about/`, name `about`)

Header band: title "About me", subtitle = headline from `owner.md`.

Layout: two columns on desktop (text left about 8/12, side panel right about 4/12), stacked on mobile.

Left column (copy written from `owner.md` "About Me" and "Career Goal", reviewed by me at the checkpoint):
- Paragraph 1: who I am and what I study.
- Paragraph 2: how I got into AI and what this course covered.
- Paragraph 3: the kind of work I want to do next.
- Optional short line about life outside school, only if `ABOUT_PERSONAL` is filled.

Right panel (light alt card):
- Headshot if `HEADSHOT_FILE` is set (rounded, with alt "Photo of Connor Beasley").
- Education line, relevant coursework as chips, honors if set.
- Buttons: "Resume" and "Contact".

The About copy lives directly in the template (it changes rarely). No new model.
