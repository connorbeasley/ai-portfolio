# Layout Spec

## base.html blocks

| Block | Purpose | Default |
|---|---|---|
| `title` | Browser tab title | Site title from `owner.md` |
| `page_header` | Dark header band under the navbar | Empty (Home overrides with its hero) |
| `content` | Main page content on light background | Empty |

Page `<title>` format: `<Page name> | <Site title>` (Home uses just the site title).

## head

- `<meta charset>`, viewport meta, `<meta name="description">` with the headline from `owner.md`.
- Google Fonts link for the three families in the design system.
- `{% bootstrap_css %}`, then `{% static 'css/site.css' %}` (site CSS after Bootstrap so it wins).
- `{% bootstrap_javascript %}` at the end of `body`.
- Added by later stages: the Bootstrap Icons stylesheet after Bootstrap's CSS (build 05), and the Chatbase embed snippet as the very last thing before `</body>` (build 10).

## Navbar

- Skip link first in the body: "Skip to main content" (visually hidden until focused), jumps to `<main id="main">`.
- Brand: my name, links to Home.
- Links, in order: Projects, Skills, Resume, About, Contact. (Projects first: it's what interviewers want.) Build 05 adds a small icon before each link, like my professor's example site.
- Right side, only when a staff user is logged in: "Admin" link to `/admin/` and a "Log out" POST button (added in stage 07; leave a comment where it goes).
- Active link: compare `request.resolver_match.url_name` to each link's name.

## Page header band (used by every page except Home)

- Dark band with the 48px x 4px glow bar, then `<h1>` page title, then a one-line subtitle in `--on-ink-muted`.
- Each page passes its own title and subtitle through the `page_header` block.

## Messages

Show Django `messages` right under the header band as Bootstrap alerts (used by stage 07).

## Footer

Three short columns on desktop, stacked on mobile:
1. My name and headline.
2. Email (mailto), LinkedIn, GitHub. External links open in a new tab.
3. "Built with Django and Bootstrap" and a link to this site's GitHub repo (TODO until stage 08 knows the URL).

## Error pages

- `404.html`: header band "Page not found", one friendly line, button back to Home and to Projects.
- `500.html`: must not depend on the database or context processors (Django renders it with a bare context). Static text, inline link to `/`.
- Both extend `base.html` except `500.html`, which is a standalone minimal page with the same colors so it can't fail.

## Placeholder pages

About, Projects, Skills, Resume, Contact each get a URL, a view, and a template with only the header band and "Coming in stage NN." Names: `about`, `projects`, `skills`, `resume`, `contact`.
