#first example  
from datetime import datetime, UTC

start = datetime.now(UTC)
# ... логика ...
duration = datetime.now(UTC) - start
print(f"Затрачено: {duration.total_seconds()} сек.")





#second example
from datetime import date

def calculate_age(birth_date):
    today = date.today()
    # Сравниваем кортежи (месяц, день), результат True(1) или False(0)
    # Если день рождения еще не наступил, вычитаем 1 из разницы лет
    age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
    return age






#third example
from datetime import date, timedelta

def get_mondays(count=4):
    current = date.today()
    # Находим сколько дней до следующего понедельника (0 - понедельник)
    days_to_monday = (7 - current.weekday()) % 7
    # Если сегодня понедельник, берем сегодняшний день или +7, если нужен строго будущий
    next_monday = current + timedelta(days=days_to_monday)
    
    for i in range(count):
        yield next_monday + timedelta(weeks=i)





#fourth example
from datetime import datetime

raw_date = "02-29" # Датa из внешнего источника без года
# Добавляем заведомо високосный год перед парсингом
safe_date = datetime.strptime(f"{raw_date}-2024", "%m-%d-%Y")
print(safe_date.strftime("%B %d, %Y"))




#fifth example
from datetime import datetime, UTC, timedelta, timezone

london_time = datetime.now(UTC)
# Токио — это UTC+9
tokyo_tz = timezone(timedelta(hours=9))
tokyo_time = london_time.astimezone(tokyo_tz)

print(f"London: {london_time.strftime('%H:%M')} UTC")
print(f"Tokyo: {tokyo_time.strftime('%H:%M')} JST")