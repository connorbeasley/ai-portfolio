# Connor Beasley - AI Portfolio

A Django site that shows every project from my AI course, with the business problem, my role, the hardest part, and what I learned for each one.

Live site: (added in stage 08)

## Run it locally

1. Create and activate a virtual environment:
   ```
   python -m venv djangovenv
   djangovenv\Scripts\activate        (Windows)
   source djangovenv/bin/activate     (Mac/Linux)
   ```
2. Install the packages: `pip install -r requirements.txt`
3. Build the database: `python manage.py migrate`
4. Start the server: `python manage.py runserver`
5. Open http://127.0.0.1:8000/
