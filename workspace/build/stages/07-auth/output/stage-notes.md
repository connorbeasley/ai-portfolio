# Build 07: Authentication
Status: approved
Date: 2026-12-10

## What changed
- Login and logout with Django's built-in views at `/users/login/` and `/users/logout/`. No sign-up, no password reset
- Login page: header band "Log in", Bootstrap form, "Log in" button; a wrong password shows Django's error message
- Navbar: staff see "Admin" and a "Log out" button (a small POST form styled as a link); visitors see nothing auth-related
- Staff draft preview: `visible_projects(request)` shows drafts to staff on the Projects list and detail pages (with a "Draft" badge and a "Draft: only you can see this page." callout). Home, Skills, and Resume stay public-only
- Staff edit form at `/projects/<slug>/edit/`: `ProjectForm` (summary, the five text sections, featured, published), written like code-conventions Pattern 3, with a "Saved." message and an "Edit" button on project pages for staff
- 12 new tests (49 total)

## Files touched
- `users/urls.py`, `users/templates/registration/login.html` (new), `users/tests.py`
- `portfolio/forms.py` (new), `portfolio/views.py`, `portfolio/urls.py`, `portfolio/tests.py`
- `portfolio/templates/portfolio/base.html`, `project_card.html`, `project.html`, `edit_project.html` (new)
- `static/css/site.css` (section 11)

## Audit
| Check | Result |
|---|---|
| No sign-up | PASS: `/users/register/` and `/users/password_reset/` return 404; no register or reset links anywhere |
| Login | PASS: `/users/login/` works; a wrong password shows an error, not a crash |
| Logout | PASS: GET returns 405 and nobody is logged out; POST logs out and returns home |
| Drafts hidden | PASS: logged out, a draft is missing from the list and its URL returns 404 |
| Drafts visible | PASS: as staff, the draft shows with a "Draft" badge and its page loads with the callout |
| Edit protection | PASS: logged out, the edit URL redirects to login; a non-staff user gets 404 |
| Edit works | PASS: staff changes the summary, sees "Saved." and the new summary (test, and your hand check) |
| Tests | PASS: 49 tests |

## Decisions
- **Only login and logout URLs** (you approved): `include('django.contrib.auth.urls')` would also have exposed Django's password reset pages, which render because the admin is installed and would crash on submit (no email service). Interview line: "I only exposed login and logout, because the reset pages would have been a broken public form."
- **Dev server note:** a brand-new app templates folder only shows up after the dev server restarts. Render always starts fresh, so this only matters locally.

## Manual test steps
1. `createsuperuser`, then log in at `/users/login/`: Admin and Log out appear in the navbar
2. Open a project, click Edit, change the summary, Save: "Saved." and the new text
3. Log out: the staff links disappear; `/users/logout/` typed into the address bar does nothing

## Open questions / TODOs
- Remember: edits made on the live site disappear on the next deploy. Real changes go through the content track.
