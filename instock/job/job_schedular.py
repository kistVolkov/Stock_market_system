from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
import pytz

def fetch_daily_data():
    """Fetch daily stock data"""
    print(f"Fetching daily data at {datetime.now()}")
    # Implementation here

def fetch_live_data():
    """Fetch live market data"""
    print(f"Fetching live data at {datetime.now()}")
    # Implementation here

# Create scheduler
scheduler = BackgroundScheduler(timezone=pytz.timezone('Asia/Kolkata'))

# Schedule jobs
scheduler.add_job(fetch_daily_data, 'cron', hour=16, minute=0)  # After market close
scheduler.add_job(fetch_live_data, 'interval', minutes=5)  # Every 5 minutes during market hours

scheduler.start()