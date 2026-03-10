from datetime import datetime, timedelta

def shift_time(ts, days):
    t = datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")
    return (t + timedelta(days=days)).strftime("%Y-%m-%d %H:%M:%S")

if __name__ == "__main__":
    ts = "2026-03-01 10:00:00"
    print(shift_time(ts, 4))
