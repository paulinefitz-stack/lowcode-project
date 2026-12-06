# Goal Tracker database (SQLite)

The database is a single file, `instance/goaltracker.db`. It uses Python's built-in
`sqlite3`, so there's nothing extra to install.

## Files

| File | What it is |
|---|---|
| `schema.sql` | Tables, rules and views. Replaces the old `schema.sql` in `goal-tracker/`. |
| `init_db.py` | Builds the database, and adds sample data if you ask it to. |

## Build it

From the `goal-tracker` folder, with your virtual environment active:

```bash
python init_db.py                 # empty database
python init_db.py --reset --seed  # rebuild with sample data
```

Sample logins (password `password123`): `aoife@example.com`, `ciaran@example.com`.
The sample dates start three weeks before the day you run the script, so the
dashboard always has recent history.

`app.py` also runs `schema.sql` at start-up. Every statement uses
`IF NOT EXISTS`, so this never wipes your data.

## Tables

| Table | Holds |
|---|---|
| `users` | Name, email (unique), hashed password |
| `goals` | Title, description, dates, acceptance threshold, share level |
| `metrics` | What a goal measures (e.g. distance in miles). One primary per goal. |
| `plan_versions` | Version 1 = original plan; each revision adds a new version with a reason |
| `weekly_targets` | Target and description for each week of a plan version |
| `entries` | Daily progress values (one per metric per day) |
| `friendships` | Friend requests: pending, accepted, declined, revoked |
| `comments` | Friends' comments on a goal |
| `feedback` | Messages from the `/contact` form |

Two views make reporting easier:
- `current_plans`: the latest plan version for each metric
- `weekly_progress`: target vs actual for every week of the current plan

## Rules the database enforces

- Exactly one primary metric per goal
- End date after start date; threshold 0–50%; targets above 0
- Share level, direction, aggregation and friendship status must be valid values
- You can't send a friend request to yourself
- Deleting a user or goal removes everything that belongs to it

Foreign keys only work if a connection runs `PRAGMA foreign_keys = ON`.
`app.py` and `init_db.py` both do this.

## Look inside

Use [DB Browser for SQLite](https://sqlitebrowser.org/) (free) to open the file,
or run queries from Python:

```bash
python -c "import sqlite3; db = sqlite3.connect('instance/goaltracker.db'); [print(r) for r in db.execute('SELECT goal, metric, week_start, target, actual FROM weekly_progress')]"
```

Useful queries:

```sql
-- Each user's goals and primary metric
SELECT u.name, g.title, m.name AS metric, m.final_target, m.unit
FROM users u JOIN goals g ON g.user_id = u.id
JOIN metrics m ON m.goal_id = g.id AND m.is_primary = 1;

-- Weeks so far, with how far off target (%)
SELECT goal, metric, week_start, target, actual,
       ROUND(100.0 * (actual - target) / target, 1) AS pct_off
FROM weekly_progress
WHERE week_start <= date('now');

-- Revision history for a goal
SELECT m.name, pv.version_no, pv.end_date, pv.final_target, pv.reason
FROM plan_versions pv JOIN metrics m ON m.id = pv.metric_id
WHERE m.goal_id = 2 ORDER BY m.id, pv.version_no;

-- Accepted friends of user 1
SELECT u.name, u.email FROM friendships f
JOIN users u ON u.id = CASE WHEN f.requester_id = 1 THEN f.addressee_id
                            ELSE f.requester_id END
WHERE f.status = 'accepted' AND 1 IN (f.requester_id, f.addressee_id);
```
