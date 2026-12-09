# Goal Tracker

A Flask app for setting goals with weekly targets and tracking actual progress against them. Built with Flask and the Python standard library only.

## Setup (Windows, Git Bash)

```bash
cd goal-tracker
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
```

## Secret key

The app reads its secret key from the `GOALTRACKER_SECRET_KEY` environment variable and refuses to start without it. The key is never stored in the code.

1. Copy the example file: `cp .env.example .env`
2. Make a random key: `python -c "import secrets; print(secrets.token_hex(32))"`
3. Paste it into `.env` after `GOALTRACKER_SECRET_KEY=`
4. Load it into your terminal (each new terminal):

   ```bash
   set -a; source .env; set +a
   ```

`.env` is in `.gitignore`, so it is never committed. Only `.env.example`, with placeholder values, is in the repo.

## Database

```bash
python init_db.py --seed      # create the database with sample data
```

The sample users share a test password. Never load sample data on a live server.

## Run

```bash
flask --app app run
```

## Tests and security checks

```bash
pytest
bandit -r . -x ./.venv,./.venv-semgrep,./tests -ll
pip-audit -r requirements.txt
```

Semgrep needs Python 3.13 or earlier, so it runs from its own environment, `.venv-semgrep`. See `docs/security-report.md`.
