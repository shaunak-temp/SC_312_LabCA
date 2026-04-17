import datetime

def log_event(event: str):
    with open("security.log", "a") as f:
        f.write(f"{datetime.datetime.now()} - {event}\n")