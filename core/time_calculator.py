from datetime import datetime, timedelta


def calculate_worktime(start_time: str, end_time: str, pause_minutes: int):

    fmt = "%H:%M"

    start = datetime.strptime(start_time, fmt)
    end = datetime.strptime(end_time, fmt)

    if end < start:
        end += timedelta(days=1)

    diff = end - start

    diff -= timedelta(minutes=pause_minutes)

    hours = diff.total_seconds() / 3600

    return hours
