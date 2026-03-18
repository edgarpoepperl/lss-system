from datetime import datetime, timedelta


def calculate_project_start(cost_breakdown, capacity):

    role_delays = {}

    max_delay_weeks = 0

    for role, data in cost_breakdown.items():

        hours_needed = data["hours"]

        if role not in capacity:
            continue

        available = capacity[role]["available"]

        if available <= 0:
            delay = 1
        else:
            delay = hours_needed / available

        delay_weeks = int(delay) + 1

        role_delays[role] = delay_weeks

        if delay_weeks > max_delay_weeks:
            max_delay_weeks = delay_weeks

    today = datetime.today()

    start_date = today + timedelta(weeks=max_delay_weeks)

    return {
        "delay_weeks": max_delay_weeks,
        "role_delays": role_delays,
        "estimated_start": start_date.strftime("%Y-%m-%d")
    }


def generate_project_timeline(schedule, estimates):

    start_date = datetime.strptime(schedule["estimated_start"], "%Y-%m-%d")

    timeline = []

    current_date = start_date

    for phase, tasks in estimates.items():

        phase_hours = 0

        for task in tasks:
            phase_hours += task["hours"]

        # 8h pro Arbeitstag
        days = max(1, int(phase_hours / 8) + 1)

        phase_start = current_date
        phase_end = phase_start + timedelta(days=days)

        timeline.append({
            "phase": phase,
            "start": phase_start.strftime("%Y-%m-%d"),
            "end": phase_end.strftime("%Y-%m-%d"),
            "hours": phase_hours
        })

        current_date = phase_end + timedelta(days=1)

    return timeline


def schedule_multiple_projects(projects, capacity):

    role_next_free = {}

    for role in capacity:
        role_next_free[role] = datetime.today()

    scheduled_projects = []

    for project in projects:

        start_candidate = datetime.today()

        for role, data in project["cost_breakdown"].items():

            hours = data["hours"]

            if role not in capacity:
                continue

            weekly = capacity[role]["available"]

            if weekly == 0:
                weeks = 1
            else:
                weeks = hours / weekly

            weeks = int(weeks) + 1

            role_free = role_next_free.get(role, datetime.today())

            if role_free > start_candidate:
                start_candidate = role_free

            role_next_free[role] = start_candidate + timedelta(weeks=weeks)

        scheduled_projects.append({
            "project": project["project"],
            "start": start_candidate.strftime("%Y-%m-%d")
        })

    return scheduled_projects