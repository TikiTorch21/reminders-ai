import ollama
from datetime import datetime
import pytz

def format_events(raw_events_string: str) -> str:
    # 1. Get current date in EST
    est_timezone = pytz.timezone('US/Eastern')
    now_est = datetime.now(est_timezone)
    # Important: We provide a clear string for the model to match against
    today_str = now_est.strftime("%b %d, %Y") 

    # 2. Advanced prompt with Few-Shot examples
    system_instructions = (
        f"You are a professional data organizer. Today's date is {today_str}.\n\n"
        "RULES:\n"
        "1. Identify events happening on TODAY's date.\n"
        "2. Put today's events under '### What you have scheduled for today'. Show ONLY the time (e.g., 05:45 PM).\n"
        "3. Put all other events under '### Upcoming'. Show the date as '{day} of {month} in {year}' AND the time.\n"
        "4. Use bullet points. Bold the event name. No intro/outro text.\n\n"
        "EXAMPLE INPUT:\n"
        f"1: Meeting from {today_str} 09:00 AM to 10:00 AM\n"
        "2: Trip from Jan 20, 2026 12:00 PM\n\n"
        "EXAMPLE OUTPUT:\n"
        "### What you have scheduled for today\n"
        "* **Meeting**: 09:00 AM to 10:00 AM\n\n"
        "### Upcoming\n"
        "* **Trip**: 20 of Jan in 2026, 12:00 PM"
    )

    try:
        response = ollama.chat(
            model="gemma3:1b",
            messages=[
                {"role": "system", "content": system_instructions},
                {"role": "user", "content": f"Format this list strictly according to the rules:\n{raw_events_string}"},
            ],
            options={
                "temperature": 0.0, # Set to 0 for maximum consistency
                "num_predict": 500   # Ensure it doesn't cut off
            }
        )
        return response['message']['content'].strip()

    except Exception as e:
        return f"Error: {str(e)}"

# Example Test
# raw_data = """
# 1: Home Game - Pot Falls from Jan 04, 2026 05:45 PM to Jan 04, 2026 07:00 PM
# 2: Basketball Practice from Jan 06, 2026 06:30 PM to Jan 06, 2026 08:30 PM
# 3: Basketball Practice from Jan 07, 2026 06:30 PM to Jan 07, 2026 08:30 PM
# """

#print(format_events(raw_data))