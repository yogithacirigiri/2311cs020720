from fastapi import FastAPI
from app.scheduler import get_schedule
from app.notifications import create_notification, get_all_notifications

app = FastAPI()

@app.get("/")
def home():
    return {"message": "API running"}

@app.get("/schedule")
def schedule():
    return get_schedule()

@app.post("/notify")
def notify(data: dict):
    return create_notification(
        data.get("title"),
        data.get("message"),
        data.get("recipients", [])
    )

@app.get("/notify")
def get_notify():
    return get_all_notifications()