# Config Router

Stable rules that apply across runs (Layer 3). Load only the sections a stage asks for.

| File | Key sections | Load when |
|---|---|---|
| `owner.md` | "Identity", "Links" | Building the navbar, footer, home, contact, resume pages |
| `owner.md` | "About Me", "Education", "Career Goal" | Building the home and about pages |
| `owner.md` | "Resume" | Building the resume page |
| `owner.md` | Full file | Build 10 (site assistant knowledge file) |
| `voice-rules.md` | Full file | Writing any text a visitor reads (content drafts, page copy, buttons, empty states) |
| `design-system.md` | "Palette", "Typography", "Spacing and Layout" | Any template or CSS work |
| `design-system.md` | "Components" | Building navbar, cards, chips, buttons, headers |
| `design-system.md` | "Project Accents" | Project cards and project detail pages |
| `design-system.md` | "Icons", "Motion", "Components" (Profile hero, Bio card) | Build 05 (About profile page, nav icons) |
| `design-system.md` | "Accessibility and Responsive Rules" | Every template stage audit |
| `code-conventions.md` | "Stack", "Settings" | Build stages 01 and 08 |
| `code-conventions.md` | "Code Rules", "Code Patterns" | Every build stage that writes Python or templates |
| `code-conventions.md` | "Testing" | Every build stage |

Placeholders look like `{{SCREAMING_SNAKE_CASE}}`. The `setup` questionnaire fills them. If a stage hits an unfilled placeholder it needs, stop and ask me.
