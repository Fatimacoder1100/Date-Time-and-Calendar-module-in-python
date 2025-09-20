#Random Date and Time Generator
import random
import time

def getRandomDate(starDate, endDate):
    print("printing random date between", starDate, "and", endDate)
    randomGenerator = random.random()
    dateFormate = '%m/%d/%Y'
    # "1/1/2020" → 1577836800.0 seconds
    starttime = time.mktime(time.strptime(starDate, dateFormate))
    endtime = time.mktime(time.strptime(endDate, dateFormate))
    # Start: 1577836800 (Jan 1, 2020)
    # End: 1733961000 (Dec 12, 2024)
    # Random: 0.35
    randomTime = starttime + randomGenerator * (endtime - starttime)
    randomDate = time.strftime(dateFormate, time.localtime(randomTime))
    return randomDate

print("Random Date = " , getRandomDate("1/1/2020", "12/13/2023"))