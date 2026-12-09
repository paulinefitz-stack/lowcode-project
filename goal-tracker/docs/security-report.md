# Security report: Goal & Plan Tracker

Session 8 practical: security audit of AI-generated code. Part of the CA2 submission.

## 1. Baseline (Step 0)

- **Date:** 2026-12-09
- **Tool:** Bandit 1.9.4, Python 3.15.0, Windows (Git Bash)
- **Command:** `bandit -r . -x ./.venv,./tests`
- **Scope:** 1,469 lines of code (`app.py`, `init_db.py`, `test_app.py`)
- **Result:** 11 issues: **0 High, 2 Medium, 9 Low** (all Medium confidence)
- **Evidence:** `security/bandit-before.json` (commit `9b47207`)

Note: `test_app.py` is in the project folder, not a `tests/` folder, so `-x ./tests` did not exclude it. Its findings are left in the baseline and triaged below.

## 2. Bandit triage (Step 1)

Command for Medium and High only: `bandit -r . -x ./.venv,./tests -ll` → 2 findings.

### Medium and High

| ID | Severity | File:line | What it means | Real? | Action |
|---|---|---|---|---|---|
| B608 | MEDIUM | app.py:429 | SQL built with an f-string: `ORDER BY version_no {order}` in `load_plan()` | No: `order` can only be `"ASC"` or `"DESC"`, chosen in code from the `latest` True/False argument. No user input reaches it, and `metric_id` is already a `?` parameter. | Fix anyway: replace the f-string with two fixed query strings so no SQL is built from variables. |
| B608 | MEDIUM | init_db.py:203 | SQL built with an f-string: `SELECT COUNT(*) FROM {t}` | No: `t` comes from `sqlite_master` (the database's own table list), in a setup script run by the developer only, never by the web app. Table names can't be `?` parameters in SQLite. | Justify: add `# nosec B608` with a comment explaining why. |

**Headline:** no real SQL injection. Every query that uses user input passes it as a `?` parameter.

### Low

| ID | Severity | File:line | What it means | Real? | Action |
|---|---|---|---|---|---|
| B105 | LOW | app.py:662 | "Hardcoded password": `"Enter a password."` | No: a validation error message, not a password. | Justify, no change. |
| B105 | LOW | app.py:664 | "Hardcoded password": `"Use a password of 10 to 200 characters."` | No: a validation error message. | Justify, no change. |
| B107 | LOW | init_db.py:47 | Default password `"password123"` for sample users | Partly: sample data only, stored hashed, but anyone who knows it could log in as a sample user if the sample database were ever put online. | Keep for local testing; record that sample data must never be loaded on a live server. |
| B105 | LOW | test_app.py:10 | Test secret key `"test-secret-key"` | No: test-only value; the real key is read from the `GOALTRACKER_SECRET_KEY` environment variable. | Justify, no change. |
| B107 | LOW | test_app.py:37 | Default test password `"correct horse battery"` | No: test data. | Justify, no change. |
| B106 | LOW | test_app.py:79 | Empty password `""` | No: a test that empty fields are rejected. | Justify, no change. |
| B105 | LOW | test_app.py:92 | Wrong password `"nope"` | No: a test that a wrong password fails. | Justify, no change. |
| B105 | LOW | test_app.py:95 | Test password `"correct horse battery"` | No: test data. | Justify, no change. |
| B105 | LOW | test_app.py:101 | Password `"y"` | No: a test that a bad login fails. | Justify, no change. |

### Common risks checked and not present

| ID | Risk | Finding in my code |
|---|---|---|
| B105/B106 | Hardcoded secret key (`app.secret_key = 'dev'`) | Not present. `app.py` reads `GOALTRACKER_SECRET_KEY` from the environment and refuses to start without it. |
| B201 | Flask `debug=True` | Not present. There is no `app.run(debug=True)`; the app is started with `flask --app app run`. |
| B311 | `random` used for security | Not present. Only `secrets` is used for tokens and salts. |
| B113 | Request without timeout | Not present. The app makes no outgoing HTTP requests. |

Passwords are hashed with `hashlib.scrypt` and a random salt.

### My review

[YOU: do you agree with each "Real?" and "Action"? Change any you disagree with.]

## 3. Semgrep (Step 2)

- **Date:** 2026-12-09
- **Tool:** Semgrep (installed with pip), run in a separate environment `.venv-semgrep` on Python 3.13, because Semgrep does not yet install on Python 3.15
- **Command:** `semgrep --config=p/python --exclude .venv --exclude .venv-semgrep .`
- **Scope:** files tracked by git; 3 Python files (`app.py`, `init_db.py`, `test_app.py`)
- **Result:** 151 rules run, **0 findings**
- **Evidence:** `security/semgrep-before.json`, `security/semgrep-before.txt`

### New findings for the triage table

None. Semgrep found nothing that Bandit missed: no missing timeouts, no unsafe deserialisation (e.g. `pickle`, `yaml.load`), and no risky Flask patterns.

### Bandit and Semgrep compared

- Semgrep did **not** flag the two f-string SQL queries that Bandit reported (B608). This supports the triage that they are not real injection risks: no user input reaches them. Bandit flags any SQL built with string formatting; Semgrep's rules look for user input flowing into the query.
- Semgrep did not flag the test passwords that Bandit did, so it reported no false positives here.
- Limits: only the free `p/python` rules were used (Semgrep says 923 "pro" rules need a login), and the scan only covers files tracked by git.

[YOU: your view on what the two tools together tell you]

## 4. pip-audit: dependencies (Step 3)

- **Date:** 2026-12-09
- **Tool:** pip-audit 2.10.1, in the app's `.venv` (Python 3.15)
- **Command:** `pip-audit -r requirements.txt`
- **Result:** **No known vulnerabilities found**
- **Evidence:** `security/pip-audit-before.txt`, `security/pip-audit-before.json`, `security/pip-freeze-full.txt`

### Fix made: pinned dependencies

`requirements.txt` was unpinned: it only said `Flask>=3.0`, so every install could pull different versions, and an audit could not say exactly what was being used. It now pins the app's runtime packages to exact versions:

| Package | Version |
|---|---|
| blinker | 1.9.0 |
| click | 8.5.0 |
| colorama | 0.4.6 |
| Flask | 3.1.3 |
| itsdangerous | 2.2.0 |
| Jinja2 | 3.1.6 |
| MarkupSafe | 3.0.4 |
| Werkzeug | 3.1.9 |

A plain `pip freeze` was not used for `requirements.txt`, because the `.venv` also holds the security tools (Bandit, pip-audit and their dependencies), which the app does not need to run. The full environment is saved separately in `security/pip-freeze-full.txt`.

### Vulnerabilities

| Package | CVE / advisory | Severity | Fixed version? | What I did |
|---|---|---|---|---|
| none | none found | n/a | n/a | n/a |

Because no vulnerability was found, no compensating controls were needed. "No known vulnerabilities" means none in the public advisory database on 2026-12-09; it should be re-run before each release, since new advisories are published all the time.

[YOU: your view]

## 5. Remediation (Step 4)

There were no High findings, so the two Medium findings were worked first. Each fix was explained before it was made, tested with `pytest` (16 tests), re-scanned with Bandit, and committed on its own.

| # | Finding | Action | Tests | Bandit after | Commit |
|---|---|---|---|---|---|
| 1 | B608 MEDIUM `app.py:429`: `ORDER BY version_no {order}` built with an f-string | **Fixed.** Replaced with two fixed queries (`_LATEST_PLAN_SQL`, `_FIRST_PLAN_SQL`); `load_plan()` picks one. No SQL is built from variables. | 16 passed | Medium 2 → 1 | `eee14d0` |
| 2 | B608 MEDIUM `init_db.py:203`: `SELECT COUNT(*) FROM {t}` | **Justified.** SQLite cannot take a table name as a `?` parameter. `t` comes from `sqlite_master`, not user input, in a setup script only the developer runs. Marked `# nosec B608` (and `# noqa: S608` for Ruff) with the reason written in a comment above it. | 16 passed | Medium 1 → 0 | `ae5dd8d` |

| 3 | Secrets (practical checklist) | **Already in place, documentation added.** `app.py` reads `GOALTRACKER_SECRET_KEY` from the environment and raises an error if it is unset (the "fails loudly" behaviour the practical asks for). Added `.env` to `.gitignore`, committed `.env.example` with placeholder values only, and wrote setup steps in `README.md` (it was empty, although the app's error message points to it). | [YOU: result] | no change expected | [YOU] |

**Secrets in Git history:** the whole history (all branches) was searched for committed secret keys. None was found; the only hard-coded key is `test-secret-key` in `test_app.py`, a test value. So no secret needs rotating.

The Low findings are justified in section 2 and left unchanged.

## 6. Before and after

[to do]
