# Skills, Resume, Contact Spec

## Skills (`/skills/`, name `skills`)

Header band: "Skills", subtitle "Tools and concepts I've used, linked to the projects where I used them."

- One section per category, in this order: AI tools, Frameworks and libraries, Languages, Platforms and dev tools, Concepts. Hide a category with no skills.
- Each category: h2, then a responsive grid of skill cards (3 columns desktop, 2 tablet, 1 mobile).
- Skill card: `id="<slug>"` on the card, name (h3), `note` if set, then "Used in:" followed by linked project titles (published only). If a skill has no published projects, leave the "Used in" line out.
- `:target` style: when the URL ends in `#skill-<slug>` (ids are prefixed with `skill-` so a slug like `chatbase` never becomes a JavaScript global and breaks the Chatbase script), that card gets a 2px accent outline and a light accent background. Add `scroll-margin-top` so the navbar doesn't cover it.
- View: get all skills ordered by category then order, and prefetch published projects (`Prefetch('projects', queryset=Project.objects.filter(is_published=True))`). Group in the view into a list of `(category label, skills)` so the template stays simple. One-line comment on the prefetch.

## Resume (`/resume/`, name `resume`)

Header band: "Resume", subtitle "Last updated <RESUME_DATE>".

Top row: "Download PDF" primary button (link to the static PDF with the `download` attribute), "View projects" outline button.

Two columns on desktop, stacked on mobile:
- Left (8/12):
  - h2 "Highlights": bullets from `RESUME_HIGHLIGHTS`.
  - h2 "Experience": entries from `RESUME_EXPERIENCE` (title, place, dates, one line). Leave this section out if empty.
  - h2 "Education": `DEGREE_LINE`, coursework chips.
- Right (4/12): h2 "AI projects" with a short list of every published project title linking to its page. This ties the resume to the portfolio.

Below both columns: the PDF embedded with `<object data="..." type="application/pdf">` at about 900px tall on desktop, hidden below `md`. Inside the object, fallback text with the download link.

Resume facts are written into the template from `owner.md`. No Experience model: the assignment marks it optional and the PDF covers it.

## Contact (`/contact/`, name `contact`)

Header band: "Contact", subtitle "The fastest way to reach me is email."

- A row of contact cards (2 columns desktop, 1 mobile), one per filled link in `owner.md` "Links": Email, LinkedIn, GitHub, Phone (only if filled), Other (only if filled).
- Each card: label, the visible address or handle, and a button ("Copy email", "Open LinkedIn", "Open GitHub", "Call").
- Email button (changed Dec 10): copies the address to the clipboard with a short commented script, then reads "Copied" for 2 seconds; a visually hidden `aria-live` line tells screen readers. No mail app opens. (The footer keeps its plain mailto link.)
- Phone button: `tel:` link.
- Nothing under the cards (decided Dec 10).
- No form. Contact is links only (decided Dec 8: a database form would lose messages when Render restarts).
