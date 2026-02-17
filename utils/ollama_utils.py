from datetime import datetime
import pytz

def format_events(events: list) -> str:
    """
    Takes a list of raw Google Calendar event dictionaries and 
    returns a beautifully formatted Markdown string.
    """
    if not events:
        return "✨ **Your schedule is clear!** No upcoming events found."

    est_timezone = pytz.timezone('US/Eastern')
    now_est = datetime.now(est_timezone).date()

    today_events = []
    upcoming_events = []

    for event in events:
        # Extract the raw start time (could be 'dateTime' or just 'date' for all-day)
        start_raw = event["start"].get("dateTime", event["start"].get("date"))
        summary = event.get('summary', '(No title)')

        # Parse the date/time
        if "T" in start_raw:
            # Format: 2026-02-15T19:00:00-05:00
            dt_obj = datetime.fromisoformat(start_raw.replace('Z', '+00:00')).astimezone(est_timezone)
            time_str = dt_obj.strftime("%I:%M %p")
            event_date = dt_obj.date()
        else:
            # Format: 2026-02-15 (All-day event)
            event_date = datetime.strptime(start_raw, "%Y-%m-%d").date()
            time_str = "All Day"

        # Categorize: Today vs. Upcoming
        if event_date == now_est:
            today_events.append(f"• **{summary}** — `{time_str}`")
        else:
            # Format date as '15 of Feb in 2026' as requested
            day = event_date.strftime("%d")
            month = event_date.strftime("%b")
            year = event_date.strftime("%Y")
            pretty_date = f"{day} of {month} in {year}"
            upcoming_events.append(f"• **{summary}**\n    _{pretty_date}_ | `{time_str}`")

    # Build the final message string
    output = []
    
    if today_events:
        output.append("📅 *Today's Schedule*")
        output.extend(today_events)
        output.append("") # Empty line for spacing

    if upcoming_events:
        output.append("🚀 *Upcoming Events*")
        output.extend(upcoming_events)

    return "\n".join(output)