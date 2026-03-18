from sqlalchemy import text
from database.connection import engine


def load_role_rates():

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT role_key, hourly_rate
                FROM role_rates
            """)
        )

        rows = result.fetchall()

    rates = {}

    for row in rows:
        rates[row.role_key] = float(row.hourly_rate)

    return rates


def load_role_capacity():

    with engine.connect() as conn:

        result = conn.execute(
            text("""
            SELECT
                e.role_key,
                SUM(e.weekly_capacity_hours) as capacity,
                COALESCE(SUM(w.booked_hours),0) as booked

            FROM employees e

            LEFT JOIN employee_workload w
            ON w.employee_id = e.id

            WHERE e.active = true

            GROUP BY e.role_key
            """)
        )

        rows = result.fetchall()

    capacity = {}

    for row in rows:

        available = float(row.capacity) - float(row.booked)

        capacity[row.role_key] = {
            "capacity": float(row.capacity),
            "booked": float(row.booked),
            "available": available
        }

    return capacity


def build_capacity_plan(cost_breakdown, capacity):

    plan = {}

    for role, data in cost_breakdown.items():

        hours_needed = data["hours"]

        if role not in capacity:
            continue

        weekly_capacity = capacity[role]["available"]

        if weekly_capacity == 0:
            weeks = 0
        else:
            weeks = hours_needed / weekly_capacity

        plan[role] = {
            "hours": hours_needed,
            "weekly_capacity": weekly_capacity,
            "weeks_required": round(weeks, 2)
        }

    return plan