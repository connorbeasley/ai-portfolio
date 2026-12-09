# Build 07: Authentication

Add login and logout for me (the site owner), plus two staff-only tools: previewing unpublished projects and editing project text from the site. Covers the assignment's "authentication where appropriate."

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| Reference | `references/auth-spec.md` | Full file | What to build and what not to |
| Config | `../../../_config/code-conventions.md` | "Code Rules" (rules 3, 4, 8), "Code Patterns" (Pattern 3) | Staff check and form pattern |
| Config | `../../../_config/design-system.md` | "Components" (buttons, Callout) | Login page and badges |
| Assignment | `../../../shared/assignment.md` | R8 | Authentication requirement |

## Process

1. Login and logout with Django's built-in auth views in the `users` app.
2. Staff draft preview on the Projects list and detail pages.
3. Staff edit form (Pattern 3). If we're short on time on Dec 10, skip this step and say so in the notes; login and draft preview alone cover R8.
4. Navbar staff links (the comment left in stage 03).
5. Add tests. Run the audit. Write `output/stage-notes.md`. Stop.

## Audit

| Check | Pass condition |
|---|---|
| No sign-up | There is no register page or link anywhere |
| Login | `/users/login/` works; a wrong password shows an error, not a crash |
| Logout | Logout is a POST form; a GET to the logout URL does not log anyone out |
| Drafts hidden | Logged out, an unpublished project is missing from lists and its URL returns 404 |
| Drafts visible | Logged in as staff, the project appears with a "Draft" badge and its page loads |
| Edit protection | Logged out, the edit URL redirects to login; logged in as a non-staff user, it returns 404 |
| Edit works | Staff can change the summary, save, and see it on the detail page with a success message |
| Tests | One test per row above |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Views, URLs, templates, forms, tests | `users/`, `portfolio/` | Code |
| Stage notes | `output/stage-notes.md` | Format in `../../CONTEXT.md` |
