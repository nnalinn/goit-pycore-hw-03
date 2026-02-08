from datetime import datetime, timedelta

def get_upcoming_birthdays(users):
    today = datetime.today().date()
    upcoming = []

    for user in users:
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        birthday_this_year = birthday.replace(year=today.year)

        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)

        delta_days = (birthday_this_year - today).days

        if 0 <= delta_days <= 7:
            congr_date = birthday_this_year
            if congr_date.weekday() == 5: 
                congr_date += timedelta(days=2)
            elif congr_date.weekday() == 6:
                congr_date += timedelta(days=1)

            upcoming.append({
                "name": user["name"],
                "congratulation_date": congr_date.strftime("%Y.%m.%d")
            })

    return upcoming