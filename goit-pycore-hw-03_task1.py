from datetime import datetime

def get_days_from_today(date_str):
    try:
        given_date = datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Неправильний формат дати")
    
    today = datetime.today()
    given_date = given_date.date()
    today = today.date()
    
    delta = today - given_date
    return delta.days
