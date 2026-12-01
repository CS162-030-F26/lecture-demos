def is_leap_year(year: int) -> bool:
    if year % 400 == 0:
        return True
    return False
