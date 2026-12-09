# Authentication Spec

## Why auth exists on a portfolio

Only one person manages this site: me. So there is no public sign-up. Auth protects the owner-only tools below. In the interview: "Visitors never need an account. Logging in lets me preview drafts and fix text from the site."

## Login and logout (`users` app)

- `users/urls.py`: `path('', include('django.contrib.auth.urls'))`, `app_name = 'users'`. Same as the Learning Log and Pickleball.
- `users/templates/registration/login.html`: extends `portfolio/base.html`, header band "Log in", Bootstrap form (`{% bootstrap_form form %}`), submit button "Log in". No "Register" link, no "Forgot password" link (no email service).
- Logout: a small form in the navbar, `method="post"`, `{% csrf_token %}`, button styled as a nav link reading "Log out". `LOGOUT_REDIRECT_URL` sends me home.
- The navbar shows nothing auth-related to visitors. I reach the login page by typing `/users/login/`. Staff see "Admin" and "Log out" in the navbar.

## Staff draft preview

- Projects list: staff see unpublished projects too, with a small "Draft" badge on the card.
- Project detail: staff can open unpublished projects; a callout at the top says "Draft: only you can see this page."
- Home, Skills, and Resume stay public-only for everyone (they're not where I review drafts).
- Use one small helper in `portfolio/views.py` for the queryset: published only, or everything when `request.user.is_staff`. One-line comment.

## Staff edit form

- URL `/projects/<slug>/edit/`, name `edit_project`, view written exactly like Pattern 3 in code-conventions.
- `ProjectForm` (ModelForm) fields: `summary`, `business_problem`, `key_features`, `role`, `challenge`, `lessons_learned`, `featured`, `is_published`. Labels match the detail page headings. Textareas 6 rows.
- Template: header band "Edit <title>", the form, "Save" and "Cancel" (back to the project).
- Callout above the form: "Edits made here last until the next deploy. To change a project for good, update its draft in the content track."
- On save: success message "Saved." and redirect to the project page.
- Staff see an "Edit" outline button in the project page's action row.

## Not built (and why, for the interview)

| Not built | Why |
|---|---|
| Public registration | Only the owner manages content |
| Password reset | Needs an email service; I can reset my password with `createsuperuser` or the Render shell |
| Adding new projects from the site | New projects go through the content track so they're saved in git and survive deploys |
| Image uploads | Render's free disk resets on restart; images live in the repo |
