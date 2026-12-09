"""Create the Goal Tracker SQLite database, optionally with sample data.

Standard library only. Run from the goal-tracker folder:

    python init_db.py                 # empty database at instance/goaltracker.db
    python init_db.py --seed          # same, plus sample users, goals and entries
    python init_db.py --reset --seed  # delete the old file first, then rebuild
    python init_db.py --db other.db   # use a different file

Sample logins (with --seed), password for both: password123
    aoife@example.com   and   ciaran@example.com
"""
import argparse
import hashlib
import math
import os
import secrets
import sqlite3
import sys
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DB = os.path.join(HERE, "instance", "goaltracker.db")
SCHEMA = os.path.join(HERE, "schema.sql")


def hash_password(password):
    """Same format as app.py: '<salt hex>$<scrypt digest hex>'."""
    salt = secrets.token_bytes(16)
    digest = hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)
    return f"{salt.hex()}${digest.hex()}"


def connect(path):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db


def create_schema(db):
    with open(SCHEMA, encoding="utf-8") as f:
        db.executescript(f.read())


# ------------------------------------------------------------ sample data
def add_user(db, name, email, password="password123"):
    return db.execute(
        "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        (name, email, hash_password(password))).lastrowid


def add_goal(db, user_id, title, description, start, end, metrics,
             acceptance_pct=0, share_level="private", week_notes=None):
    """metrics: list of dicts (name, unit, direction, aggregation,
    start_value, final_target, primary). Builds plan v1 and weekly targets
    the same way app.py does."""
    goal_id = db.execute(
        "INSERT INTO goals (user_id, title, description, start_date, end_date,"
        " acceptance_pct, share_level) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (user_id, title, description, start.isoformat(), end.isoformat(),
         acceptance_pct, share_level)).lastrowid
    weeks = math.ceil((end - start).days / 7)
    metric_ids = {}
    for m in metrics:
        mid = db.execute(
            "INSERT INTO metrics (goal_id, name, unit, direction, aggregation,"
            " start_value, final_target, is_primary) VALUES (?,?,?,?,?,?,?,?)",
            (goal_id, m["name"], m["unit"], m["direction"], m["aggregation"],
             m.get("start_value", 0), m["final_target"],
             int(m.get("primary", False)))).lastrowid
        metric_ids[m["name"]] = mid
        pv = db.execute(
            "INSERT INTO plan_versions (metric_id, version_no, end_date,"
            " final_target, reason) VALUES (?, 1, ?, ?, 'Original plan')",
            (mid, end.isoformat(), m["final_target"])).lastrowid
        for i in range(weeks):
            if m["aggregation"] == "sum":
                target = m["final_target"] / weeks
            else:
                sv = m.get("start_value", 0)
                target = sv + (m["final_target"] - sv) * (i + 1) / weeks
            note = (week_notes or {}).get(i, f"Week {i + 1}: {m['name'].lower()}"
                                             f" target {target:g} {m['unit']}")
            db.execute(
                "INSERT INTO weekly_targets (plan_version_id, week_start,"
                " target_value, description) VALUES (?, ?, ?, ?)",
                (pv, (start + timedelta(days=7 * i)).isoformat(),
                 round(target, 2), note))
    return goal_id, metric_ids


def add_entries(db, metric_id, start, values, note=""):
    """values: one per day from start; None skips that day."""
    for i, v in enumerate(values):
        if v is not None:
            db.execute(
                "INSERT INTO entries (metric_id, entry_date, value, note)"
                " VALUES (?, ?, ?, ?)",
                (metric_id, (start + timedelta(days=i)).isoformat(), v, note))


def seed(db):
    today = date.today()
    start = today - timedelta(days=21)          # three weeks of history

    aoife = add_user(db, "Aoife Byrne", "aoife@example.com")
    ciaran = add_user(db, "Ciarán Walsh", "ciaran@example.com")

    # Goal 1: marathon training, two metrics, shared in full with friends.
    marathon, m = add_goal(
        db, aoife, "Dublin Marathon training",
        "Build up weekly mileage so I can finish the marathon comfortably.",
        start, start + timedelta(weeks=16),
        [{"name": "Distance", "unit": "miles", "direction": "increase",
          "aggregation": "sum", "final_target": 320, "primary": True},
         {"name": "Long run", "unit": "miles", "direction": "increase",
          "aggregation": "latest", "start_value": 6, "final_target": 20}],
        acceptance_pct=10, share_level="full")
    # Runs on 4 days a week; week 3 is short so it shows amber/red.
    week = [4, None, 5, None, 6, None, 5]
    add_entries(db, m["Distance"], start, week + week + [3, None, 4, None, 3, None, None])
    add_entries(db, m["Long run"], start, [None] * 6 + [7] + [None] * 6 + [8] + [None] * 6 + [8])

    # Goal 2: weight loss, a "decrease" metric using the latest reading.
    weight_goal, w = add_goal(
        db, aoife, "Lose a stone before summer",
        "Lose 6 kg steadily by cooking at home and walking at lunchtime.",
        start, start + timedelta(weeks=12),
        [{"name": "Weight", "unit": "kg", "direction": "decrease",
          "aggregation": "latest", "start_value": 78, "final_target": 72,
          "primary": True}],
        acceptance_pct=5, share_level="summary")
    add_entries(db, w["Weight"], start,
                [78, None, None, 77.6, None, None, 77.4,
                 None, None, 77.0, None, None, None, 76.9,
                 None, None, 76.5, None, None, 76.4, None])

    # Goal 3: Ciarán learning Irish, private.
    _, irish = add_goal(
        db, ciaran, "Learn conversational Irish",
        "Study Irish for 30 minutes most days to hold a basic conversation.",
        start, start + timedelta(weeks=10),
        [{"name": "Study time", "unit": "minutes", "direction": "increase",
          "aggregation": "sum", "final_target": 1500, "primary": True}])
    add_entries(db, irish["Study time"], start,
                [30, 30, None, 45, 30, None, 20] * 3)

    # A revision: Aoife pushes the weight goal out two weeks (plan v2).
    weight_end = start + timedelta(weeks=14)
    pv2 = db.execute(
        "INSERT INTO plan_versions (metric_id, version_no, end_date,"
        " final_target, reason) VALUES (?, 2, ?, 72, ?)",
        (w["Weight"], weight_end.isoformat(),
         "Holiday in week 5, so I'm giving myself two extra weeks.")).lastrowid
    for i in range(14):
        target = 78 + (72 - 78) * (i + 1) / 14
        db.execute(
            "INSERT INTO weekly_targets (plan_version_id, week_start,"
            " target_value, description) VALUES (?, ?, ?, ?)",
            (pv2, (start + timedelta(days=7 * i)).isoformat(), round(target, 2),
             f"Week {i + 1}: weigh in at {target:.1f} kg or less"))
    db.execute("UPDATE goals SET end_date = ? WHERE id = ?",
               (weight_end.isoformat(), weight_goal))

    # Friends and a comment.
    db.execute("INSERT INTO friendships (requester_id, addressee_id, status)"
               " VALUES (?, ?, 'accepted')", (aoife, ciaran))
    db.execute("INSERT INTO comments (goal_id, author_id, body) VALUES (?, ?, ?)",
               (marathon, ciaran, "Great first fortnight! Don't let week 3 slip."))
    db.execute("INSERT INTO feedback (name, email, message) VALUES (?, ?, ?)",
               ("Ciarán Walsh", "ciaran@example.com",
                "Could the dashboard show my streak more clearly?"))


# ------------------------------------------------------------------- main
def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--db", default=DEFAULT_DB, help="database file path")
    p.add_argument("--seed", action="store_true", help="add sample data")
    p.add_argument("--reset", action="store_true",
                   help="delete the existing database file first")
    args = p.parse_args(argv)

    os.makedirs(os.path.dirname(os.path.abspath(args.db)), exist_ok=True)
    if args.reset and os.path.exists(args.db):
        os.remove(args.db)

    db = connect(args.db)
    try:
        create_schema(db)
        if args.seed:
            if db.execute("SELECT COUNT(*) FROM users").fetchone()[0]:
                sys.exit("The database already has users. Use --reset --seed "
                         "to rebuild it with sample data.")
            seed(db)
        db.commit()
        tables = [r[0] for r in db.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table'"
            " AND name NOT LIKE 'sqlite_%' ORDER BY name")]
        print(f"Database ready: {args.db}")
        for t in tables:
            # Table names cannot be "?" parameters in SQLite. t comes from
            # sqlite_master (the database's own table list), not from user
            # input, and this script is only run by the developer.
            sql = f"SELECT COUNT(*) FROM {t}"  # nosec B608  # noqa: S608
            n = db.execute(sql).fetchone()[0]  # nosemgrep
            print(f"  {t:<15} {n:>4} rows")
    finally:
        db.close()


if __name__ == "__main__":
    main()
