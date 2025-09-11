from fastapi import FastAPI, Depends, Query
from typing import List, Optional
from .models import EventCreate, EventResponse, UserInfo
from .crud import get_all_events, create_event
from .auth import get_current_user

app = FastAPI(title="Sports Events API", version="1.0.0")

@app.get("/")
async def root():
    return {"message": "Sports Events API is running!", "status": "OK"}

@app.get("/test-db")
async def test_database():
    try:
        from .database import get_db_connection
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT 1 as test")
            result = cursor.fetchone()
            return {"status": "Database connected successfully", "test_query": result[0]}
    except Exception as e:
        return {"status": "Database connection failed", "error": str(e)}

@app.get("/events", response_model=List[EventResponse])
async def list_events(
    sport_type: Optional[str] = Query(None, description="Filter by sport type"),
    location: Optional[str] = Query(None, description="Filter by location")
):
    return get_all_events(sport_type=sport_type, location=location)

@app.post("/events", response_model=EventResponse)
async def add_event(
    event: EventCreate,
    current_user: dict = Depends(get_current_user)
):
    return create_event(event, current_user)