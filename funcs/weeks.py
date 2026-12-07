import datetime as dt

from objects.configuration import Schedule


def week_anchor(d: dt.date) -> dt.date:
    """Monday of the release week containing d."""
    return d - dt.timedelta(days=d.weekday())


def target_week(schedule: Schedule, on_date: dt.date) -> dt.date:
    """Week a feed should show: live week for PRINT, the print week that became digitally
    available this week for the delayed schedules (platform windows, week-snapped)."""
    if schedule is Schedule.DIGITAL_1M:
        return week_anchor(on_date - dt.timedelta(days=30))
    if schedule is Schedule.DIGITAL_3M:
        return week_anchor(on_date - dt.timedelta(days=90))
    if schedule is Schedule.DIGITAL_6M:
        return week_anchor(on_date - dt.timedelta(days=180))
    return week_anchor(on_date)
