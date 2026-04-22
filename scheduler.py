import schedule
import time
import os

def run_pipeline():
    os.system("python scraper.py")
    os.system("python cleaner.py")
    os.system("python db.py")
    print("Pipeline completed")

schedule.every().day.at("09:00").do(run_pipeline)

print("Scheduler started... Waiting for 09:00")

while True:
    schedule.run_pending()
    time.sleep(60)