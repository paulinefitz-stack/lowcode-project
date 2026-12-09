# AI-usage log: Goal & Plan Tracker

This log is a graded part of CA2. It feeds the AI Fluency declaration (Delegation, Description, Discernment, Diligence). Prompts are pasted **exactly** as typed.

> **Draft prepared by Claude on 6 Dec 2026 from my chat history, at my request.** The facts (prompts, files, commits, checks) are taken from the chats. Everything marked **[YOU: …]** is my own judgement and must be written by me before this is final. Prompts with typos are kept as typed.

## Tools I used

| Tool | Version or plan | What I used it for |
|---|---|---|
| Claude (claude.ai, web and desktop app) | [YOU: plan, e.g. Pro] | Contact form, goal tracker spec and build, Git help, Make automation design, database and data model, Ruff and pytest labs, CA2 gap check |
| Gemini | [YOU: free / paid] | Week 1 Flask hello world and contact form (named in Week 1 commit messages) |
| Make (make.com) | Free plan | Off-track alert automation |

## Summary of entries

| # | Date | Task | Tool | Decision |
|---|---|---|---|---|
| 1 | 2026-10-27 | Week 1 contact form | Claude | [YOU] |
| 2 | 2026-10-28 | Week 1–2 Git and Flask troubleshooting | Claude | [YOU] |
| 3 | 2026-10-28 | Improve the goal tracker spec and set up the repo | Claude | Modified |
| 4 | 2026-10-28 | Build the goal tracker proof of concept | Claude | [YOU] |
| 5 | 2026-11-11 | Understand data-model concepts before my paper sketch | Claude | Accepted (explanation only) |
| 6 | 2026-11-11 | Design and build the off-track alert in Make | Claude + Make | Modified |
| 7 | 2026-11-11 | Build a SQLite database for the app | Claude | [YOU] |
| 8 | 2026-11-11 | Data-model interview for the expanded app | Claude | Modified |
| 9 | 2026-12-02 | Week 7 Lab 1: Ruff lint | Claude | [YOU] |
| 10 | 2026-12-02 | Week 7 Lab 2: pytest tests and the bug | Claude | [YOU] |
| 11 | 2026-12-06 | Find what I had committed and recover lost files | Claude | Accepted |
| 12 | 2026-12-06 | Answer the open questions in the data model | Claude | Modified |
| 13 | 2026-12-06 | CA2 gap check against the Session 5 kit | Claude | [YOU] |
| 14 | 2026-12-09 | Session 8 Step 0: Bandit security baseline | Claude | [YOU] |
| 15 | 2026-12-09 | Session 8 Step 1: Bandit triage | Claude | [YOU] |
| 16 | 2026-12-09 | Session 8 Step 2: Semgrep scan | Claude | [YOU] |
| 17 | 2026-12-09 | Session 8 Step 3: pin and audit dependencies | Claude | [YOU] |
| 18 | 2026-12-09 | Session 8 Step 4: fix the two B608 findings | Claude | [YOU] |
| 19 | 2026-12-09 | Session 8 Step 4: secrets (.env, .env.example, README) | Claude | [YOU] |
| 20 | 2026-12-09 | Session 8 Step 5: after scans and before/after summary | Claude | [YOU] |
| 21 | 2026-12-09 | Session 8 stretch: custom Semgrep rules | Claude | [YOU] |

## Log entries

---

### Entry 1: Week 1 contact form

- **Date:** 2026-10-27
- **Tool:** Claude (claude.ai)
- **Task (why I used AI here):** [YOU: e.g. the Week 1 task to generate a contact form with AI and compare tools]
- **Prompt (verbatim):**

  ```text
  Add a contact form to your Flask 3.x application. Fields name required name (max 100 characters), email (required validated), message (required max 1000 words), phone number must be numeric and include area code. Address must include Eircode validation. It must render at /contact with fields for name, email and message. It must validate that the email
  address is well-formed server side. It must reject empty name or message
  fields with a visible error. Validate "server side". Standard library only. Must run on Python 3.11. On invalid input re-render the form with errors and preserve what was typed. It must look sleek and professional and be user friendly
  ```

- **What it produced:** a single-file Flask `app.py` with a `/contact` form, server-side validation (email, Irish phone with area code, Eircode), CSRF token, honeypot field, and `requirements.txt` (Flask only). It tested the validators but said it had not opened the app in a browser.
- **Decision:** [YOU: Accepted / Modified / Rejected. My Week 1 commit names Gemini as the tool used, so say whether Claude's version was the one I compared against]
- **Why:** [YOU]
- **What I checked:** [YOU]
- **Decisions the AI made that I did not specify:** treated phone, address and Eircode as required (from the word "must"); Irish-only phone validation; a session-based CSRF token with a random secret key that changes on restart; saving submissions to a JSON Lines file.
- **Commit:** [YOU: Week 1 commit, e.g. "Add contact form (generated with Gemini, chosen over … for …)"]

---

### Entry 2: Week 1–2 Git and Flask troubleshooting

- **Date:** 2026-10-28
- **Tool:** Claude (claude.ai)
- **Task (why I used AI here):** I didn't understand Git messages and kept getting "Not Found" in Flask.
- **Prompt (verbatim, first message):**

  ```text
  Admin@DESKTOP-PD2IEGT UCRT64 ~/Documents/Week 1/flask_app v2 (main)
  $ git status
  On branch main
  nothing to commit, working tree clean
  WHAT DOES THIS MEAN AND HOW DO I FIX
  ```

- **What it produced:** explanations and commands only, no app code: what `git status` means, checking `.venv` wasn't committed, amending commit messages to the format the assignment asked for, and finding that two projects were both using port 5000 (my Week 2 folder was serving the Week 1 app). It also walked me through the Week 2 security test: removing the HTML `required` attribute to test server-side validation, and trying `<script>alert(1)</script>` in the form.
- **Decision:** [YOU]
- **Why:** [YOU]
- **What I checked:** ran `git status`, `git log` and `flask routes` myself after each fix.
- **Decisions the AI made that I did not specify:** none recorded. [YOU: check]
- **Commit:** [YOU: amended Week 1 commit messages]

---

### Entry 3: Improve the goal tracker spec and set up the repo

- **Date:** 2026-10-28
- **Tool:** Claude (claude.ai)
- **Task (why I used AI here):** to turn my rough idea into a build-ready spec.
- **Prompt (verbatim):**

  ```text
  help me improve this app spec Spec 
  Design an app in run in latest version of Flask that will managing and measuring progress against goals, such as marathon training, weight lost, learning a language, completing a syllabus.  The user will set a set a target date and what they what achieved
  A calendar plan will be generated.  The user in the app will plot by week as an example what weekly target they need to meet, e.g. run 4 miles, lose 2lb.  The will track in the app their target, their actual progress and deficit/over achievement.  They can link with friends to share progress & get feedback. They can re-define their target as needed and extend timeline but keep track or original target. A graph on progress will be generated for actual v's target. 

  Fields name required name required name (max 100 characters), email (required validated), goal (required max 50 words), end target date must be numeric, weekly target  (required max 50 words), weekly target date must be numeric, 
  It must render at /contact with fields for name, email, goal and end target. It must validate that the email address is well-formed server side. It must reject empty name, email, end target date, end goal, weekly target or weekly target date fields with a visible error. Validate "server side". Standard library only. Must run on Python 3.11 or later. On invalid input re-render the form with errors and preserve what was typed. It must look sleek and professional and be user friendly
  ```

- **What it produced:** a revised spec. It pointed out problems in mine: the form was at `/contact`, the date fields were ambiguous, "standard library only" conflicts with Flask, and there was no way to measure progress. Then Git help to add a `goal-tracker` folder to `lowcode-project`.
- **Decision:** Modified
- **Why:** it recommended a separate repository; **I chose a `goal-tracker` folder inside `lowcode-project` instead.** [YOU: why]
- **What I checked:** `git status` and GitHub after each push.
- **Decisions the AI made that I did not specify:** [YOU: e.g. data model, routes and acceptance criteria in the revised spec]
- **Commit:** `a14e48b` Start goal tracker project; `bf14f2d` / `8d79bf3` README and ignore editor backup files

---

### Entry 4: Build the goal tracker proof of concept

- **Date:** 2026-10-28
- **Tool:** Claude (claude.ai)
- **Task (why I used AI here):** the Session 3 task to build a full application with an AI agent, from my spec.
- **Prompts (verbatim):**

  ```text
  hELP ME IMPROVE AND ASK ME QUESTIONS
  ```

  ```text
  This is the spec for a new application, please create a proof of concept version as per the spec, ask me any verifying questions as you work through the spec and build the entire web application
  ```

- **My decisions when it asked:** multiple goals plus a combined dashboard; mutual friends; several metrics per goal; on track means hitting the exact target, with a threshold each user sets; one primary metric per goal; daily entries that roll up into weeks; email and password login; the app lives in my `lowcode-project` repo. Later: beating a target counts as met; each week's description is required; green / amber (up to 25% off) / red (more than 25% off); friends must already have an account.
- **What it produced:** `app.py`, `schema.sql`, 14 templates, `static/style.css`, `test_app.py`, `requirements.txt`, the build-ready spec (.md and .pdf).
- **Decision:** [YOU]
- **Why:** [YOU]
- **What I checked:** ran it locally, created an account and logged progress. [YOU: add anything else]
- **Decisions the AI made that I did not specify:** `ON DELETE CASCADE` on every foreign key; friendship statuses pending/accepted/declined/revoked; three sharing levels (private, summary, full) with new goals private; scrypt password hashing; the app refuses to start without `GOALTRACKER_SECRET_KEY`. [YOU: add others]
- **Commit:** `0c2ddd4` Add Goal Tracker proof of concept (I kept my original README with `git restore`)

---

### Entry 5: Understand data-model concepts before my paper sketch

- **Date:** 2026-11-11
- **Tool:** Claude (claude.ai)
- **Task (why I used AI here):** to understand the concepts. **The sketch itself had to be done on paper, without AI, so I asked for an explanation only.**
- **Prompt (verbatim):**

  ```text
  1.      project working on relational database design tutorial · primary key foreign key         ask is to Sketch your data model on paper. Not in a tool, not with an AI. Paper.
  ·        What are your entities?
  ·        What fields does each have, and which are required?
  ·        How do they relate?
  ·        If you delete a project, what should happen to its tasks? You decide, not the AI.  Explain this to me
  ```

- **What it produced:** an explanation using a different example (a library: member, book, author), so it didn't answer my assignment for me: entities, required fields, primary and foreign keys, one-to-many and many-to-many, and the delete options (CASCADE, RESTRICT, SET NULL, archive). Plus a checklist for the sketch.
- **Decision:** Accepted (explanation only; the sketch was mine)
- **Why:** [YOU]
- **What I checked:** [YOU]
- **Decisions the AI made that I did not specify:** none; it deliberately left the design to me.
- **Commit:** none

---

### Entry 6: Design and build the off-track alert in Make

- **Date:** 2026-11-11
- **Tool:** Claude (claude.ai) and Make
- **Task (why I used AI here):** to learn webhooks vs polling and idempotency, write the business-process document, and get step-by-step help building the scenario in Make.
- **Prompt (verbatim):**

  ```text
  I am working on automating a business process 

  ## Business problem
  (what is done manually today, by whom, how often, how long it takes)

  ## Trigger
  (what event starts this — and is it a webhook or a poll?)

  ## Steps
  1.
  2.

  ## Failure questions
  - What if it fires twice?
  - What if a step fails halfway?
  - What data crosses a third party, and is any of it personal?
  ```

- **What it produced:** a draft business-process document (business problem, webhook trigger, steps, failure questions, GDPR points), then click-by-click help building the Make scenario: a "Processed Alerts" data store, webhook trigger, duplicate check, amber/red router, Gmail emails, retry error handlers, and storing incomplete runs.
- **Decision:** Modified
- **Why:** I rewrote parts of the draft myself, e.g. daily as well as weekly checks, and the user/coach/friend wording. [YOU: add your reasons]
- **What I checked:** tested each branch with curl from Git Bash; both alerts arrived and a duplicate was blocked. Screenshots taken, with the webhook URL and email address hidden.
- **Decisions the AI made that I did not specify:** a webhook rather than polling (the app runs locally, so Make can't reach it); an event ID made of user + goal + week + status to block duplicates; sending only the % off target, never actual weights, to minimise health data. [YOU: check]
- **Commit:** [YOU: if the write-up is committed]

---

### Entry 7: Build a SQLite database for the app

- **Date:** 2026-11-11
- **Tool:** Claude (claude.ai)
- **Task (why I used AI here):** [YOU: e.g. turning the tables my October app used into a proper database with rules, a setup script and sample data]
- **Prompt (verbatim):**

  ```text
  you helped me create an app on october 28th, referncing that app I want you to help me create database is sqlite
  ```

- **What it produced:** a new `schema.sql` (9 tables with more CHECK rules, plus two views, `weekly_progress` and `current_plans`), `init_db.py` (`--seed` adds sample data) and `DATABASE.md`.
- **Decision:** [YOU]
- **Why:** [YOU]
- **What I checked:** on 6 Dec, `py -m pytest -q` (16 passed), rebuilt with `py init_db.py --reset --seed`, used the app in the browser, and ran the course's `tools/check_db.py` (no orphan rows, no unsafe SQL, foreign keys on).
- **Decisions the AI made that I did not specify:**
  - `ON DELETE CASCADE` kept on all 9 foreign keys (flagged by `check_db.py`; [YOU: keep or change])
  - Limits: acceptance threshold 0 to 50%, entry note up to 200 characters, comment up to 1,000 characters, name up to 100, email up to 254
  - Sample data: aoife@example.com and ciaran@example.com (password `password123`), three goals
- **Commit:** `be48aaa` (committed 6 Dec, see Entry 11)

---

### Entry 8: Data-model interview for the expanded app

- **Date:** 2026-11-11
- **Tool:** Claude (claude.ai)
- **Task (why I used AI here):** [YOU: e.g. to be interviewed about my expanded idea one question at a time, so the decisions were mine and written down before any SQL]
- **Prompt (verbatim):**

  ```text
  can you interview me I am not a professional developer, my app idea as per previous session is an App that will allow members to plan and track their own goals/projects written by themselves or others.  It can be standalone checklists (such as holiday packing) or checklists integrated into plans such as eating plan into diet or a plan tracking progress +/- % achievement of goal
  ```

  [YOU: I also gave instructions based on the kit's Prompt 01 (one question at a time, no code, list decisions I did not specify). Paste that prompt here exactly if it was separate.]

- **What it produced:** `docs/data-model.md` (draft) and `docs/interview-notes.md` (my answers word for word).
- **Decision:** Modified
- **Why:** I corrected the draft with review comments: confirmed passwords are stored scrambled, explained what "Cost" meant, and explained paid plans with check-ins. [YOU]
- **What I checked:** read it table by table; every guess was marked for me to confirm.
- **Decisions the AI made that I did not specify:** listed at the end of `docs/data-model.md`, e.g. splitting a plan into the author's original and each member's own copy.
- **Commit:** `be48aaa` (6 Dec)

---

### Entry 9: Week 7 Lab 1: Ruff lint

- **Date:** 2026-12-02
- **Tool:** Claude (claude.ai, desktop app with access to my computer)
- **Task (why I used AI here):** [YOU]
- **Prompt (verbatim):**

  ```text
  Open a terminal in week07/lab1 and install Ruff
  ```

- **What it produced:** found my `week07/lab1` folder and opened a terminal there; explained each Ruff finding in the lab file: unsorted imports (I001), unused imports (F401), a list as a default argument (B006), SQL built from a variable, a SQL injection risk (S608, fixed with a `?` parameter), a typo `totl` (F841/F821), and a bare `except` (E722). In the goal tracker, it suggested `# noqa` comments with reasons for findings that were safe (test-only keys and passwords, and SQL that was already parameterised).
- **Decision:** [YOU]
- **Why:** [YOU]
- **What I checked:** `py -m ruff check . --select F,S` until it said "All checks passed!" [YOU: check]
- **Decisions the AI made that I did not specify:** marking findings as safe with `# noqa` rather than changing the code. [YOU: keep or change]
- **Commit:** `2b27625` Fix Ruff lint issues (goal tracker); [YOU: week07 Lab 1 commit]

---

### Entry 10: Week 7 Lab 2: pytest tests and the bug

- **Date:** 2026-12-02
- **Tool:** Claude (claude.ai)
- **Task (why I used AI here):** the lab asked me to generate tests from a specification and compare them with tests written by hand.
- **Prompts (verbatim):**

  ```text
  WRITE Pytest tests for this function
  ```

  ```text
  I have a Python function is_valid_title(title) in a file called
  validators.py.
  Here is its specification:
  - The title must not be empty or only spaces.
  - The title can be up to 200 characters long. 200 is allowed.
  Write pytest tests based ONLY on this specification. Do not guess
  how the code works. Include: a normal title, an empty title, a title of
  only spaces, and titles of exactly 199, 200 and 201 characters.
  Start the file with: from validators import is_valid_title
  ```

- **What it produced:** first chat: 17 tests from the docstring; 2 failed and found a real bug (the code used `<` instead of `<=`, so a 200-character title was rejected). Second chat: 6 tests from the spec only, then help with the bug report and the push.
- **Decision:** [YOU]
- **Why:** [YOU]
- **What I checked:** ran the tests, fixed `<` to `<=`, broke it again to see the tests fail, restored it.
- **Decisions the AI made that I did not specify:** in the first chat, spaces at the start or end don't count towards the 200 characters (it said I could delete that test). [YOU: keep or change]
- **Commit:** `163f12d` in `paulinefitz-stack/week07` (bug report, both test files, fixed `validators.py`)

---

### Entry 11: Find what I had committed and recover lost files

- **Date:** 2026-12-06
- **Tool:** Claude (claude.ai, with access to my project folder through the desktop app)
- **Task (why I used AI here):** I didn't know which database work had been committed.
- **Prompt (verbatim):**

  ```text
  can you update me on any sql or database things I ask you about and where I got to
  ```

- **What it produced:** a summary of all past database work. Using my `git log` and `git status` output, it found that the 11 Nov files had never been committed, and only an early draft of `data-model.md` was in Downloads. It rebuilt all five files from the 11 Nov chat, including my review changes, and saved them into the `goal-tracker` folder.
- **Decision:** Accepted
- **Why:** [YOU]
- **What I checked:** `grep -c "Yearly" docs/data-model.md` returned 2 (final version); `py -m pytest -q`: 16 passed.
- **Decisions the AI made that I did not specify:** removed the line about a ready-made `goaltracker.db` from `DATABASE.md`.
- **Commit:** `be48aaa` Add SQLite database setup, data model and Ruff config

---

### Entry 12: Answer the open questions in the data model

- **Date:** 2026-12-06
- **Tool:** Claude (claude.ai)
- **Task (why I used AI here):** to work through the open questions one at a time and have my answers logged in my own words.
- **Prompt (verbatim):**

  ```text
  go back for my open questions I will answer them now
  ```

- **What it produced:** updates to `docs/data-model.md` and `docs/interview-notes.md`: use cases, heat-map colours for off target and over target, life notes, rebaselining, checklists, comments, nominated contacts vs support buddies, buddy credits, co-authors, pricing models and hosting licences, plus online-only sections (organisation, consent, payments) marked for later.
- **Decision:** Modified
- **Why:** I changed several suggestions, e.g. "Reason" became "Life note", "Former member" became "Verified past user", ratings under 3 stars need a written review, duration can be days or weeks. [YOU]
- **What I checked:** each change was read back to me before it was saved. [YOU]
- **Decisions the AI made that I did not specify:** about 20 still marked "(GUESS: please check)" in `docs/data-model.md`.
- **Commit:** `3496916` Update data model: answers to open questions and pricing models

---

### Entry 13: CA2 gap check against the Session 5 kit

- **Date:** 2026-12-06
- **Tool:** Claude (claude.ai)
- **Task (why I used AI here):** to compare my repo with what the CA2 marker looks for.
- **Prompt (verbatim):**

  ```text
  ok how do I give you access to database folder
  ```

- **What it produced:** read the Lab Guide, the CA2 kit, the Week 5 brief, the course guide and the project brief; ran `tools/check_db.py` on my app and database; made a spreadsheet, "CA2 Data Layer Gap Check" (gaps and the 9 delete rules); drafted this log.
- **Decision:** [YOU]
- **Why:** [YOU]
- **What I checked:** [YOU]
- **Decisions the AI made that I did not specify:** it first said 5 delete rules were flagged and corrected this to 9 after checking again.
- **Commit:** [YOU: when this log is committed]

---

### Entry 14: Session 8 Step 0: Bandit security baseline

- **Date:** 2026-12-09
- **Tool:** Claude (claude.ai)
- **Task (why I used AI here):** to run the Session 8 security baseline on my Windows PC and get past install errors.
- **Prompt (verbatim):**

  ```text
  I'm am back on the course app, ask is this Session 8 Practical — Security Audit of AI-Generated Code
  ```

  (followed by the Step 0 commands from the practical, then my terminal output pasted twice)
- **What it produced:** ran Bandit on a copy of my goal-tracker branch to preview the result; gave Windows/Git Bash versions of the commands (`source .venv/Scripts/activate` instead of `bin`); diagnosed the failed install: Semgrep's dependency `ruamel.yaml.clib` has no build for Python 3.15, and because all three tools were in one `pip install`, Bandit and pip-audit didn't install either; told me to install `bandit pip-audit` on their own and run Semgrep later under Python 3.13.
- **Decision:** [YOU]
- **Why:** [YOU]
- **What I checked:** ran Bandit on my own PC; it matched the preview exactly: 1,469 lines, 11 issues (0 High, 2 Medium B608 SQL, 9 Low B105/B106/B107 hardcoded password). [YOU: anything else]
- **Decisions the AI made that I did not specify:** left `test_app.py` in the baseline even though `-x ./tests` doesn't exclude it (my tests aren't in a `tests/` folder), so 7 of the 9 Low issues come from test passwords; called both Medium findings likely false positives, to be confirmed at the fix step.
- **Commit:** `9b47207` Session 8: Bandit baseline before fixes (0 High, 2 Medium, 9 Low)

---

### Entry 15: Session 8 Step 1: Bandit triage

- **Date:** 2026-12-09
- **Tool:** Claude (claude.ai)
- **Task (why I used AI here):** to triage every Bandit finding into `docs/security-report.md`.
- **Prompt (verbatim):** I pasted the Step 1 instructions from the practical, starting:

  ```text
  Step 1 — Bandit (Lab Block 1)
  bandit -r . -x ./.venv,./tests -ll        # medium and high only
  ```

- **What it produced:** `docs/security-report.md` with the baseline, a triage table for the 2 Medium and 9 Low findings, and a check of the common risks named in the practical (hardcoded secret key, debug mode, `random`, requests without timeout), none of which are in my code.
- **Decision:** [YOU]
- **Why:** [YOU]
- **What I checked:** [YOU: e.g. looked at app.py:429 and init_db.py:203 myself]
- **Decisions the AI made that I did not specify:** marked both B608 findings as false positives; proposed fixing `app.py:429` anyway (two fixed queries) but only justifying `init_db.py:203` with `# nosec`; treated the 7 test-file findings as false positives; flagged `password123` sample data as "partly real".
- **Commit:** `36f8d85` Session 8 Step 1: Bandit triage in security report

---

### Entry 16: Session 8 Step 2: Semgrep scan

- **Date:** 2026-12-09
- **Tool:** Claude (claude.ai)
- **Task (why I used AI here):** to get Semgrep running (it failed to install on Python 3.15) and add the results to my security report.
- **Prompt (verbatim):** I pasted the Step 2 instructions from the practical, starting:

  ```text
  Step 2 — Semgrep
  semgrep --config=p/python --json -o security/semgrep-before.json .
  ```

- **What it produced:** setup steps for a separate Python 3.13 environment (`.venv-semgrep`, added to `.gitignore`); scan commands with `--exclude` for both environments and a text copy of the output; after my scan, section 3 of `docs/security-report.md` (0 findings, comparison with Bandit).
- **Decision:** [YOU]
- **Why:** [YOU]
- **What I checked:** ran Semgrep on my own PC: 151 rules, 3 files, 0 findings. [YOU: anything else]
- **Decisions the AI made that I did not specify:** used a separate environment rather than downgrading the app's Python; added `--exclude .venv --exclude .venv-semgrep` to the practical's commands; did not log in to Semgrep for the extra pro rules; interpreted Semgrep not flagging the f-string SQL as support for the Bandit triage.
- **Commit:** `de18727` Session 8 Step 2: Semgrep scan (0 findings)

---

### Entry 17: Session 8 Step 3: pin and audit dependencies

- **Date:** 2026-12-09
- **Tool:** Claude (claude.ai)
- **Task (why I used AI here):** to pin `requirements.txt` and record the pip-audit result in my security report.
- **Prompt (verbatim):** I pasted the Step 3 instructions from the practical, starting:

  ```text
  Step 3 — Dependencies (Lab Block 2)
  pip freeze > requirements.txt      # if yours is still unpinned, this is the fix
  ```

- **What it produced:** checked my `requirements.txt` (only `Flask>=3.0`); warned that a plain `pip freeze` would add Bandit, pip-audit and their dependencies; gave a `grep` command that pins only Flask and its 7 dependencies; after my run, section 4 of `docs/security-report.md`.
- **Decision:** [YOU]
- **Why:** [YOU]
- **What I checked:** `cat requirements.txt` showed 8 pinned packages; pip-audit reported no known vulnerabilities. I first ran the commands in the wrong environment (`.venv-semgrep`), which overwrote `requirements.txt`; re-running in `.venv` fixed it. [YOU: anything else]
- **Decisions the AI made that I did not specify:** filtered `pip freeze` instead of using it as the practical says; saved the full freeze separately as evidence; did not make a separate `requirements-dev.txt` for the security tools.
- **Commit:** `24917c8` Session 8 Step 3: pin requirements, pip-audit (no known vulnerabilities)

---

### Entry 18: Session 8 Step 4: fix the two B608 findings

- **Date:** 2026-12-09
- **Tool:** Claude (claude.ai)
- **Task (why I used AI here):** to explain each Medium finding, then fix or justify it, one commit per fix.
- **Prompt (verbatim):** I pasted the Step 4 instructions from the practical, starting:

  ```text
  Step 4 — Remediate
  Work high severity first. For each fix:
  ```

- **What it produced:** an explanation of B608 (SQL injection) and why `app.py:429` was not really exploitable; edited `load_plan()` in `app.py` on my PC to use two fixed queries; then added a justification comment and `# nosec B608` to `init_db.py:203`; section 5 of `docs/security-report.md`. It checked my files matched GitHub before editing, and ran the tests on its own copy first.
- **Decision:** [YOU]
- **Why:** [YOU]
- **What I checked:** Fix 1: `pytest` 16 passed; Bandit Medium went from 2 to 1. Fix 2: `pytest` 16 passed; Bandit Medium went from 1 to 0, High 0.
- **Decisions the AI made that I did not specify:** fixed `app.py:429` even though it was a false positive, rather than just justifying it; justified `init_db.py:203` with `# nosec` instead of rewriting it; added `# noqa: S608` so Ruff stays quiet too; left the Low findings as they are.
- **Commit:** `eee14d0` Fix B608 in app.py; `ae5dd8d` Justify B608 in init_db.py

---

### Entry 19: Session 8 Step 4: secrets (.env, .env.example, README)

- **Date:** 2026-12-09
- **Tool:** Claude (claude.ai)
- **Task (why I used AI here):** to check the secrets part of Step 4 and add what was missing.
- **Prompt (verbatim):** same Step 4 instructions as Entry 18 (the "Secrets" part).
- **What it produced:** confirmed `app.py` already reads the secret key from the environment and refuses to start without it; searched my whole Git history and found no committed secret (only the test value `test-secret-key`); added `.env` to `.gitignore`; created `.env.example` with placeholders; wrote setup steps in `README.md`, which was empty; added row 3 to section 5 of the security report.
- **Decision:** [YOU]
- **Why:** [YOU]
- **What I checked:** `cat .env.example` showed placeholder values only, no real key; `pytest` 16 passed. [YOU: anything else]
- **Decisions the AI made that I did not specify:** kept my variable name `GOALTRACKER_SECRET_KEY` and existing error message instead of the practical's `os.environ["SECRET_KEY"]`; did not add `python-dotenv` (standard library only), so `.env` is loaded with `set -a; source .env; set +a`; wrote the whole README, including a warning not to load sample data on a live server.
- **Commit:** `b706d2d` Secrets: ignore .env, add .env.example with placeholders, document setup in README

---

### Entry 20: Session 8 Step 5: after scans and before/after summary

- **Date:** 2026-12-09
- **Tool:** Claude (claude.ai)
- **Task (why I used AI here):** to run the "after" scans and finish the security report.
- **Prompt (verbatim):** I pasted the Step 5 instructions from the practical, starting:

  ```text
  Step 5 — Prove the improvement
  bandit -r . -x ./.venv,./tests -f json -o security/bandit-after.json
  ```

- **What it produced:** adjusted scan commands (Bandit also excluding `.venv-semgrep`; Semgrep run from its own environment; text copies saved); after my scans, sections 6–8 of `docs/security-report.md`: the before/after table with my real numbers (not the practical's example numbers) and the acceptance criteria checklist.
- **Decision:** [YOU]
- **Why:** [YOU]
- **What I checked:** after scans on my PC: Bandit 0 High, 0 Medium, 9 Low (1 skipped by `nosec`); Semgrep 0 findings; pip-audit no known vulnerabilities. [YOU: anything else]
- **Decisions the AI made that I did not specify:** added `./.venv-semgrep` to the Bandit exclude list for the "after" scan only; ticked every acceptance criterion as met; left the summary (section 8) for me to write.
- **Commit:** `3ea0169` Session 8 Step 5: after scans and before/after summary

---

### Entry 21: Session 8 stretch: custom Semgrep rules

- **Date:** 2026-12-09
- **Tool:** Claude (claude.ai)
- **Task (why I used AI here):** to write a custom Semgrep rule for a pattern specific to my app.
- **Prompt (verbatim):**

  ```text
  can you do the stretch
  ```

- **What it produced:** `security/rules/goal-tracker.yml` with two rules: `sqlite-execute-fstring` (the f-string SQL pattern Bandit found and `p/python` missed) and `flask-render-template-string` (the practical's example); tested them on my before code (2 findings, the same lines as Bandit B608) and after code; added `# nosemgrep` to the justified line in `init_db.py`; section 8 of the security report.
- **Decision:** [YOU]
- **Why:** [YOU]
- **What I checked:** [YOU: e.g. ran the rule on my PC and got 0 findings; pytest result]
- **Decisions the AI made that I did not specify:** chose the f-string SQL rule as the app-specific one; also included the practical's `render_template_string` example; suppressed the justified `init_db.py` line with `# nosemgrep` rather than leaving it reported; did not add a rule test file, because a deliberately unsafe `.py` example would show up in my Bandit scans.
- **Commit:** [YOU]
