# Projects Spec

## URLs

| URL | Name | View |
|---|---|---|
| `/projects/` | `projects` | List of published projects, optional `?category=<key>` filter |
| `/projects/<slug>/` | `project` | One published project |

## Projects list page

- Page header band: title "Projects", subtitle "Everything I built in my AI course, with the problem each one solves."
- Filter row: pill links "All" plus one per category that has at least one published project. The current one is marked active (`aria-current="true"`). Plain links with query strings, no JavaScript.
- Grid of project cards: 3 columns on desktop, 2 on tablet, 1 on mobile. Order by `order`.
- Card contents, top to bottom: category label (mono, uppercase), title (h3), `course_label` if set (small, muted), summary, up to 4 tool chips (then "+N more" text if there are more), "View project" link. The whole card links to the detail page; chips are not separate links on the card (avoids links inside links).
- Empty state (no projects match): one line, "No projects in this category yet." and a link to All.

## Project detail page

Header band (style depends on `header_style`):
- `standard`: category label, `<h1>` title (D1), `course_label` if set, summary (D2) as the lead line, `date_completed` as "Completed <Mon YYYY>" if set. Accent as the 6px bottom edge.
- `deed-card`: same content inside the deed card described in the design system. The strip label reads "PROJECT DEED".

Action row right under the header (only buttons whose URL is set): demo button (`demo_label`) as primary, "View code on GitHub" as outline. `demo_note` in small muted text under the buttons.

If `related_project` is set: a callout right under the action row: `related_label` linking to that project.

Body sections in this exact order, each an `<h2>` with the accent bar:

| # | Heading text | Field | Display |
|---|---|---|---|
| D3 | The business problem | `business_problem` | Paragraphs (`linebreaks` filter) |
| D4 | Tools used | `tools` | Chips linking to `/skills/#<slug>`, in skill order |
| D5 | Key features | `features_list()` | Bulleted list |
| D6 | My role | `role` | Paragraphs |
| D7 | Biggest challenge | `challenge` | Paragraphs |
| D8 | What I learned | `lessons_learned` | Paragraphs |
| D9 | Screenshots | `image`, then `screenshots` | Main image first, then each screenshot as `<figure>` with `<figcaption>`. Each image links to the full-size file in a new tab. 2-column grid on desktop, 1 on mobile. |
| D10 | Links | `github_url`, `demo_url` | Repeat the buttons here as text links. If neither exists: "This project has no public link. Screenshots above show it working." |

D1 and D2 live in the header, so the page shows all ten.

Footer of the detail page: "Previous project" and "Next project" links by `order` (published only), plus "All projects". No previous on the first, no next on the last.

## Missing image safety

`CompressedStaticFilesStorage` returns a URL even for a missing file, so the page never crashes; the browser just shows the alt text. Stage 09 checks that every image actually exists.

## Not in this stage
- Edit buttons and draft previews (stage 07).
- Home page featured projects (stage 05).
