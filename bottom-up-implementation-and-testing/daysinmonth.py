# Copy this function into daysinmonth.py. Write at least one Pytest test for it
# in test_daysinmonth.py. If you have Pytest installed, and you have a copy of
# leapyear.py from our previous lectures, run the test and make sure it
# passes (if not, just submit a screenshot of your test code).

# Submit screenshot(s) of your work to Canvas -> modules -> week 10 -> Pytest
# in-class activity

from leapyear import is_leap_year

def days_in_month(month: int, year: int) -> int:
    if month == 2 and is_leap_year(year):
        return 29
    elif month == 2:
        return 28
    elif month in [9, 4, 6, 11]:
        return 30
    else:
        return 31


