from google.oauth2 import service_account
from googleapiclient.discovery import build
from datetime import datetime, timezone

def fetch_calendar_events():
    SERVICE_ACCOUNT_FILE = "myagent-480620-72672c8ff7e4.json"
    CALENDAR_ID = "mannemprateek2@gmail.com"  # e.g. yourname@gmail.com
    SCOPES = ["https://www.googleapis.com/auth/calendar"]

    credentials = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE,
        scopes=SCOPES
    )

    service = build("calendar", "v3", credentials=credentials)

    now = datetime.now(timezone.utc).isoformat()

    events = service.events().list(
        calendarId=CALENDAR_ID,
        timeMin=now,
        maxResults=5,
        singleEvents=True,
        orderBy="startTime"
    ).execute()

    for event in events.get("items", []):
        startTime = event["start"].get("dateTime", event["start"].get("date"))
        endTime = event["end"].get("dateTime", event["start"].get("date"))
        eventName = event.get('summary', '(No title)')
