from typing import List, Optional
from .database import get_db_connection
from .models import EventCreate, EventResponse
from psycopg2.extras import RealDictCursor

def get_all_events(sport_type: Optional[str] = None, location: Optional[str] = None) -> List[EventResponse]:
    with get_db_connection() as conn:
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # Query both tables
        query = """
        SELECT id, event_name, sport_type, description, event_location, event_address,
               event_startdatetime, event_enddatetime, link, creation_timestamp,
               'ORIGINAL' as source, NULL as created_by_user_id, 
               NULL as created_by_user_name, NULL as created_by_user_email
        FROM sports_events
        UNION ALL
        SELECT id, event_name, sport_type, description, event_location, event_address,
               event_startdatetime, event_enddatetime, link, creation_timestamp,
               source, created_by_user_id, created_by_user_name, created_by_user_email
        FROM sports_events_user_added
        """
        
        conditions = []
        params = []
        
        if sport_type:
            conditions.append("sport_type ILIKE %s")
            params.append(f"%{sport_type}%")
        
        if location:
            conditions.append("event_location ILIKE %s")
            params.append(f"%{location}%")
        
        if conditions:
            query = f"SELECT * FROM ({query}) combined WHERE {' AND '.join(conditions)}"
        
        cursor.execute(query, params)
        results = cursor.fetchall()
        
        return [EventResponse(**dict(row)) for row in results]

def create_event(event: EventCreate, user_info: dict) -> EventResponse:
    with get_db_connection() as conn:
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        query = """
        INSERT INTO sports_events_user_added 
        (event_name, sport_type, description, event_location, event_address,
         event_startdatetime, event_enddatetime, link, created_by_user_id, 
         created_by_user_name, created_by_user_email)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        RETURNING *
        """
        
        cursor.execute(query, (
            event.event_name, event.sport_type, event.description,
            event.event_location, event.event_address, event.event_startdatetime,
            event.event_enddatetime, event.link, user_info["user_id"],
            user_info["user_name"], user_info["user_email"]
        ))
        
        result = cursor.fetchone()
        conn.commit()
        
        return EventResponse(**dict(result))