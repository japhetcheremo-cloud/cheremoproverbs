# Cheremo Proverbs

A Django publishing website with a black-and-red editorial design. Visitors can browse and search published proverbs and submit their own for moderation. Submissions are **not** published automatically.

## Run on Windows

1. Install Python 3.11+.
2. Open this folder in VS Code.
3. Open Terminal and run:

```powershell
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```

4. Visit http://127.0.0.1:8000/
5. Open http://127.0.0.1:8000/admin/ to manage categories, publish proverbs and review submissions.

## First setup

In Django Admin:
- Add categories such as Humour, Relationships, Wisdom, Life and Society.
- Add a proverb, set Status to Published, and optionally mark it Featured.
- Review incoming submissions under Submissions. Select pending entries and use **Approve selected submissions and create proverbs**.

## Notes before deployment

- Set a strong `SECRET_KEY`, `DEBUG=False`, and production `ALLOWED_HOSTS`.
- Configure PostgreSQL using `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and `DB_PORT`.
- Configure HTTPS, secure cookies, static file serving, backups, and email before public launch.
- This starter uses SQLite locally. `psycopg` is included for PostgreSQL deployment.
- Add spam protection (e.g. Turnstile), privacy/terms pages, and rate limiting before opening public submissions widely.
