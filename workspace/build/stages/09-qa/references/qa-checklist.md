# QA Checklist

Run every check twice: locally with DEBUG off (set `RENDER=1` and `SECRET_KEY=x`, run `collectstatic`, then `runserver`; WhiteNoise serves the static files), and on the live URL.

## Requirements trace

| ID | Check |
|---|---|
| R1 to R7 | Each page loads from the navbar on desktop and mobile |
| R8 | Models, views, templates used throughout; login works; staff-only pages are protected |
| P1 to P6 | Each required project has a published detail page; P6 shows "Campus SkillSwap" in its `course_label` |
| D1 to D10 | Open every project page; all ten items present in order; no TODO text visible |
| M1, M2 | Project model with the suggested fields (mapping in build 02 `models.md`); Skill model exists |
| X1 to X5 | Consistent header bands, cards, buttons on every page; every page reachable in 2 clicks from Home |
| S1 | Repo is public, README has live link and run steps |
| S2 | Live Render URL loads every page |

## Content checks

| Check | How |
|---|---|
| No placeholders | Search templates, fixtures, and `owner.md` for `{{`, `TODO`, "Sample Project", "lorem" |
| Voice | Search fixtures and templates for an em dash and each banned word in `voice-rules.md` |
| Images exist | For every `image` path in every fixture, the file exists under `static/` |
| Alt text | No empty or "image"/"screenshot" alt text |
| Links work | Every GitHub and demo URL opens (I check these by hand; list them for me) |
| Demo health | Each live demo (Chatbase, n8n, etc.) works today and still has credits |

## Visual and accessibility checks

| Check | How |
|---|---|
| 375px | Every page at phone width: no sideways scroll, readable text, tappable buttons |
| Keyboard | Tab through Home and one project page: focus ring always visible, skip link works |
| Contrast | No `--glow` text on light backgrounds; no custom accent fails 4.5:1 with white |
| Titles | Every page has a unique browser tab title |
| 404 | Bad URL on the live site shows the styled 404 |

## Interview-day checks (morning of the interview)

1. Open the live site 5 minutes early to wake it up.
2. Click through every project page once.
3. Open each live demo once.
4. Have the GitHub repo open in a second tab.
