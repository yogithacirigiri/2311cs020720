# Vehicle Maintenance & Notification System

## Overview
This project is a FastAPI backend system that includes:
- Vehicle scheduling using heap-based algorithm
- Load balancing across mechanics
- Notification system using REST APIs

---

## Tech Stack
- Python
- FastAPI
- Uvicorn
- Heapq (Priority Queue)

---

## Project Structure
app/
├── main.py
├── scheduler.py
├── notifications.py

---

## How to Run

### Install dependencies
pip install fastapi uvicorn

---

### Run server
python -m uvicorn app.main:app --reload

---

### Open in browser
Home:
http://127.0.0.1:8000

Schedule API:
http://127.0.0.1:8000/schedule

Notifications API:
http://127.0.0.1:8000/notify

---

### API Documentation (Swagger)
http://127.0.0.1:8000/docs

---

## API Endpoints

GET /
Returns API status

GET /schedule
Returns vehicle-mechanic assignment

GET /notify
Returns all notifications

POST /notify
Creates a new notification

Example POST body:
{
  "title": "Test",
  "message": "Hello students",
  "recipients": [1,2,3]
}

---

## Algorithm Used
- Greedy scheduling
- Min Heap (priority queue)
- Load balancing logic

---

## Features
- FastAPI backend
- Scheduling system
- Notification system
- Swagger UI support

---

## Author
Backend Assignment Project