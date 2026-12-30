"""Run with python -m unittest discover -s analysis."""

import unittest
from datetime import date

import duckdb

from run import HERE


EVENTS = """
    (1, 1, '2025-09-16 09:00:00', 'home_view', NULL),
    (1, 2, '2025-09-16 09:00:05', 'navigation', NULL),
    (1, 3, '2025-09-16 09:00:09', 'home_view', NULL),
    (1, 4, '2025-09-16 09:00:14', 'navigation', NULL),
    (1, 5, '2025-09-16 09:00:16', 'task_view', 'policy_document'),
    (1, 6, '2025-09-16 09:00:30', 'task_start', 'policy_document'),
    (1, 7, '2025-09-16 09:00:40', 'task_complete', 'policy_document'),
    (2, 1, '2025-09-16 10:00:00', 'home_view', NULL),
    (2, 2, '2025-09-16 10:00:04', 'navigation', NULL),
    (2, 3, '2025-09-16 10:00:09', 'navigation', NULL),
    (3, 1, '2025-09-07 23:59:00', 'task_view', 'claim_evidence'),
    (3, 2, '2025-09-08 00:00:20', 'task_start', 'claim_evidence'),
    (4, 1, '2025-09-10 12:00:00', 'home_view', NULL)
"""


class VisitDefinition(unittest.TestCase):
    def test_clicks_without_a_confirmed_task_are_not_a_success(self):
        with duckdb.connect() as db:
            db.execute("SET TimeZone='UTC'")
            db.execute("CREATE TEMP MACRO unix_timestamp(t) AS epoch(t)")
            db.execute(f"""
                CREATE TABLE events AS
                SELECT session_id, event_no, CAST(at_time AS TIMESTAMP) AS event_time, 'North' AS region,
                       'mobile' AS device, 'cards' AS homepage, event_name, task
                FROM (VALUES {EVENTS}) e(session_id, event_no, at_time, event_name, task)
            """)
            db.execute((HERE / "redesign.sql").read_text(encoding="utf-8").split("-- COMMAND ----------")[0])
            rows = db.execute("""
                SELECT session_id, week_start, period, entry, started_task, completed, clicks_to_start,
                       CAST(seconds_to_start AS INTEGER), looped
                FROM visits ORDER BY session_id
            """).fetchall()
            self.assertEqual(rows, [
                # Looped back to the homepage, then finished: two clicks and 30 seconds before the start.
                (1, date(2025, 9, 15), "After", "Homepage", 1, 1, 2, 30, 1),
                # Two clicks and no task: stays in the denominator without a start or a success.
                (2, date(2025, 9, 15), "After", "Homepage", 0, 0, None, None, 0),
                # Entered directly a minute before the deployment week and never finished.
                (3, date(2025, 9, 1), "Before", "Direct", 1, 0, 0, 80, 0),
                # Session 4 started during the deployment week and is excluded.
            ])
