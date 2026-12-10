# Design System

Direction: **dark shell, light reading.** The navbar, page heroes, project header bands, and footer are dark navy with a bright cyan accent (the "tech" look). Everything people actually read sits on light backgrounds (the "professional" look). Bootstrap 5 does the layout; `static/css/site.css` holds these tokens as CSS variables. Every contrast pair below was checked and passes WCAG AA (4.5:1 or better).

## Palette

| Token | Hex | Use | Contrast |
|---|---|---|---|
| `--ink` | `#0B1220` | Dark shell background (navbar, hero, footer) | |
| `--ink-raised` | `#111A2E` | Cards and panels on dark backgrounds | |
| `--on-ink` | `#E6EDF7` | Main text on dark | 15.9 on ink |
| `--on-ink-muted` | `#94A3B8` | Secondary text on dark | 7.3 on ink |
| `--glow` | `#22D3EE` | Accent on dark only (links, underline bars, focus rings) | 10.4 on ink |
| `--paper` | `#FFFFFF` | Main reading background | |
| `--paper-alt` | `#F5F7FB` | Alternating light sections | |
| `--line` | `#E3E8F0` | Borders and dividers on light | |
| `--text` | `#1F2937` | Body text on light | 14.7 on paper |
| `--text-muted` | `#5B6475` | Secondary text on light | 6.0 on paper, 5.6 on paper-alt |
| `--accent` | `#0E7490` | Links, primary buttons on light (white text on it) | 5.4 |
| `--chip-bg` | `#EEF2F7` | Tool chip background (text is `--text`) | 13.1 |

Rule: `--glow` never appears as text on a light background (it fails contrast there). Use `--accent` instead.

## Typography

Load from Google Fonts in `base.html`: Space Grotesk (600, 700), Inter (400, 500, 600), JetBrains Mono (500).

| Element | Font | Size | Weight |
|---|---|---|---|
| Hero name (home) | Space Grotesk | 3rem desktop, 2.25rem mobile | 700 |
| h1 | Space Grotesk | 2.25rem | 700 |
| h2 (section headings) | Space Grotesk | 1.5rem | 600 |
| h3 (card titles) | Space Grotesk | 1.2rem | 600 |
| Body | Inter | 1rem, line-height 1.65 | 400 |
| Small / meta | Inter | 0.875rem | 500 |
| Tool chips, category labels | JetBrains Mono | 0.8rem, uppercase for category labels | 500 |

Long text (project sections, about page) is capped at about 70 characters per line (`max-width: 70ch`).

## Icons

Bootstrap Icons (one pinned stylesheet link in `base.html`, added in build 05), used the way my professor's example site uses icons: before each nav link, before section headings on the About page, and before each contact line in the profile hero. Icons are decoration, so each gets `aria-hidden="true"` and always sits next to visible text. A more distinctive icon style may replace this later; keep icon use in templates simple so it's easy to swap.

## Motion

CSS only, subtle, 0.2 to 0.3s: cards lift slightly on hover (2px up, slightly stronger shadow), links and buttons fade. No scroll-triggered effects (those need JavaScript). Everything is turned off under `@media (prefers-reduced-motion: reduce)`.

## Spacing and Layout

- Bootstrap 5 grid and `.container` (max 1140px).
- Page sections: `py-5`. Gap between cards: `g-4`.
- Corner radius: 12px for cards and panels, 999px for chips and pills, 8px for buttons.
- Shadows: one soft shadow on cards (`0 1px 3px rgba(11,18,32,.08)`), slightly stronger on hover. No other shadows.
- Every page except Home and About starts with a short dark **page header band** (title + one-line subtitle), then light content. About opens with the **profile hero** instead.

## Components

| Component | Look |
|---|---|
| Navbar | Dark (`--ink`), site title left in Space Grotesk, links right. Active link has a 2px `--glow` underline. Collapses to a hamburger below `md`. |
| Footer | Dark. Name, email, LinkedIn, GitHub, and "Built with Django" in `--on-ink-muted`. |
| Home hero | Dark, full width. Name, headline, two buttons (View projects, Resume). Background: a faint CSS grid pattern (repeating linear gradients at 4% opacity). No stock images. |
| Page header band | Dark, about 30% the height of the home hero. A short `--glow` bar (48px x 4px) above the title. |
| Project card | White, `--line` border, radius 12px, 4px top border in the project accent. Shows category label, title, one-sentence summary, up to 4 tool chips, "View project" link. Whole card is clickable. |
| Tool chip | `--chip-bg` pill, JetBrains Mono, links to that skill on the Skills page. |
| Primary button | `--accent` background, white text. On dark backgrounds use `--glow` background with `--ink` text. |
| Outline button | 1px border in current text color, transparent background. |
| Detail section | h2 with a small accent bar to its left, then the text. Sections separated by `--line` dividers. |
| Callout | `--paper-alt` panel with a 4px left border in the project accent. Used for related-project links at the bottom of a project page, the draft notice, and the edit-form note. |
| Profile hero (About page) | Modeled on my professor's Profile page. Dark (`--ink`), full width. Round headshot on the left (about 220px, 4px `--on-ink` border, soft shadow); on the right: name (h1), the degree line in `--on-ink-muted`, then contact lines (email, LinkedIn, location), each with an icon. Stacks and centers below `md`. Without a headshot file, a round "CB" initials badge (`--ink-raised` circle, `--glow` letters) takes its place. |
| Bio card (About page) | White card, `--line` border, radius 12px, soft shadow. Optional square photo on the left (about 260px, `object-fit: cover`, radius 12px), then an h3 with an icon and one short paragraph. The photo moves above the text below `md`. Cards stack with `g-4` spacing. |
| Chat bubble (site assistant) | Chatbase's own widget, bottom-right on every page. Its colors are set in Chatbase to match the site (`--ink` bubble, `--glow` or `--accent` highlights). Not styled from `site.css`. |

## Project Accents

Each project has an `accent_color` (from its fixture). It colors the card's top border, the detail header band's bottom edge, and section bars. White text must be readable on it (all colors below pass).

| Category | Default accent | Contrast with white |
|---|---|---|
| Automation (n8n) | `#B45309` amber | 5.0 |
| AI agent (LangChain) | `#047857` green | 5.5 |
| Generative media | `#BE185D` pink | 6.0 |
| Machine learning | `#1D4ED8` blue | 6.7 |
| Web app (Django) | `#0E7490` teal | 5.4 |

A project can override its category default. Any override must be dark enough for white text (4.5:1 or better).

**Detail header:** dark band, title in `--on-ink`, accent as a 6px bottom edge. Every project uses this one style.

## Accessibility and Responsive Rules

- Every image has meaningful `alt` text (from the fixture). Decorative patterns are CSS only.
- Visible focus ring on every link and button (2px `--glow` on dark, 2px `--accent` on light).
- Never use color alone to show meaning; categories also show a text label.
- Works at 375px wide: no sideways scrolling, cards stack to one column, navbar collapses, buttons go full width under `sm`.
- External links open in a new tab with `rel="noopener"` and say so for screen readers (visually hidden "(opens in new tab)").
- No custom JavaScript, except the Contact page's copy-email script (approved Dec 10; announces "Email address copied" to screen readers). The only other scripts are Bootstrap's bundled JS (navbar toggle) and the Chatbase embed (site assistant, build 10).
- The chat bubble must not block navigation or buttons at 375px wide.
