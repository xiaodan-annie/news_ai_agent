import schedule
import time
from core.pipeline import run_pipeline


def scheduler():

    schedule.every(15).minutes.do(run_pipeline)

    while True:

        schedule.run_pending()

        time.sleep(30)



"""
def scheduler():

    # refresh every 15 minutes
    schedule.every(15).minutes.do(run_pipeline)

    # daily report
    schedule.every().day.at("07:00").do(run_pipeline)

    while True:
        schedule.run_pending()
        time.sleep(30)
"""