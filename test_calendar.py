from google.oauth2 import service_account
from googleapiclient.discovery import build
from datetime import datetime, timezone
import pytz
def fetch_calendar_events():
    SERVICE_ACCOUNT_FILE = "myagent-480620-72672c8ff7e4.json"
    CALENDAR_ID = "mannemprateek2@gmail.com"
    SCOPES = ["https://www.googleapis.com/auth/calendar"]
    
    credentials = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE,
        scopes=SCOPES
    )

    service = build("calendar", "v3", credentials=credentials)

    # Get current time in UTC
    est = pytz.timezone('US/Eastern')
    now = datetime.now(est).isoformat()

    events_result = service.events().list(
        calendarId=CALENDAR_ID,
        timeMin=now,
        maxResults=10, # Let's grab up to 10 so the agenda feels full
        singleEvents=True,
        orderBy="startTime"
    ).execute()

    # This 'items' is a list of dictionaries. 
    # Each dictionary has 'summary', 'start', 'end', etc.
    events = events_result.get("items", [])
    
    return events

print(fetch_calendar_events())