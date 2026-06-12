# date_utils.py

from datetime import datetime, timedelta

DATE_FORMAT = "%m/%d/%Y"


def add_days(date_str: str, days: int) -> str:
    date_obj = datetime.strptime(date_str, DATE_FORMAT)
    return (date_obj + timedelta(days=days)).strftime(DATE_FORMAT)


def subtract_days(date_str: str, days: int) -> str:
    date_obj = datetime.strptime(date_str, DATE_FORMAT)
    return (date_obj - timedelta(days=days)).strftime(DATE_FORMAT)


def days_between(date1_str: str, date2_str: str) -> int:
    date1 = datetime.strptime(date1_str, DATE_FORMAT)
    date2 = datetime.strptime(date2_str, DATE_FORMAT)
    return (date2 - date1).days


def today() -> str:
    return datetime.now().strftime(DATE_FORMAT)


def is_past_due(date_str: str) -> bool:
    date_obj = datetime.strptime(date_str, DATE_FORMAT)
    return date_obj.date() < datetime.now().date()


def is_today(date_str: str) -> bool:
    date_obj = datetime.strptime(date_str, DATE_FORMAT)
    return date_obj.date() == datetime.now().date()