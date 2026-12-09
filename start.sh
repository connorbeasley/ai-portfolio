#!/bin/bash
# Render runs this file to start the site.

# Build the database tables.
python manage.py migrate

# Start the web server.
gunicorn ai_portfolio.wsgi:application
