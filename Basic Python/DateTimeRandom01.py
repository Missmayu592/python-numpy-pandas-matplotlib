import random
from datetime import datetime, timezone, timedelta
import os

number = random.randint(1,10)
choice = random.choice(["apple","banana","mango","coconut","orange","maskmeloan"])

print(number)
print(choice)


utc_time = datetime.now(timezone.utc)
print(utc_time) #2026-12-10 10:17:38.150578+00:00
amsterdm = utc_time + timedelta(hours=2)
print(amsterdm) 


current_dir = os.getcwd()
print(current_dir)