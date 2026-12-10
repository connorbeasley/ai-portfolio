# Connor Beasley - AI Portfolio

A Django site that shows every project from my AI course, with the business problem, my role, the hardest part, and what I learned for each one.

- Live site: https://connor-beasley-ai-portfolio.onrender.com/
- Code: https://github.com/connorbeasley/ai-portfolio

The live site runs on Render's free tier, so the first visit after a quiet stretch can take up to a minute to wake up.

## Run it locally

1. Create and activate a virtual environment:
   ```
   python -m venv djangovenv
   djangovenv\Scripts\activate        (Windows)
   source djangovenv/bin/activate     (Mac/Linux)
   ```
2. Install the packages: `pip install -r requirements.txt`
3. Build the database: `python manage.py migrate`
4. Load the projects and skills: `python manage.py loaddata portfolio/fixtures/skills.json portfolio/fixtures/project-*.json`
   (On Windows PowerShell, list each `project-*.json` file by name instead of using `*`.)
5. Start the server: `python manage.py runserver`
6. Open http://127.0.0.1:8000/
