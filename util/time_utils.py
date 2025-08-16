import calendar
import time
from datetime import datetime

def getDateTimeNow():
    """
        Format example: "2021-05-28 23:45:15"
    """
    now = str(datetime.now())
    now = now.split(".")[0]
    return now

def getTimestampNow():
    return calendar.timegm(time.gmtime())

def getTimestampDetailed():
    return datetime.datetime.now().timestamp()