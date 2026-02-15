from google.oauth2 import service_account
from googleapiclient.discovery import build
from datetime import datetime, timezone

def fetch_calendar_events():
    SERVICE_ACCOUNT_FILE = "myagent-480620-72672c8ff7e4.json"
    CALENDAR_ID = "mannemprateek2@gmail.com"
    SCOPES = ["https://www.googleapis.com/auth/calendar"]
    text=[]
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

    if len(events) > 0: 
        for event in events.get("items", []):
            startTime = event["start"].get("dateTime", event["start"].get("date"))
            endTime = event["end"].get("dateTime", event["end"].get("date"))
            eventName = event.get('summary', '(No title)')

            # print(eventName)
            # --- formatting only ---
            if "T" in startTime:
                startTime = datetime.fromisoformat(startTime).strftime("%b %d, %Y %I:%M %p")
            if "T" in endTime:
                endTime = datetime.fromisoformat(endTime).strftime("%b %d, %Y %I:%M %p")
            text.append(f"{eventName} from {startTime} to {endTime}")
        return text
    else:
        return "No upcoming events"


fetch_calendar_events()