# Django Blog UI

Bootstrap-based Django blog interface with:

- responsive base layout
- home, detail, login, signup, and create-post pages
- conditional navbar for guests and authenticated users
- edit/delete controls, likes, comments, pagination, and dark mode UI

## Local setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Render deployment

1. Push the repository to GitHub.
2. Create a new Render Web Service from the repo.
3. Use the build command `pip install -r requirements.txt`.
4. Use the start command `gunicorn blogproject.wsgi:application`.
5. Add a PostgreSQL database on Render and set `DATABASE_URL`.
6. Set `SECRET_KEY`, `DEBUG=False`, and `ALLOWED_HOSTS` in Render environment variables.
7. Run `python manage.py migrate` after deployment or use Render's deploy hook.
