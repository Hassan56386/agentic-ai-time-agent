# ai_agent/time_agent.py

from google import adk
import requests

# Tool function: fetch current time from worldtimeapi.org
def get_time(city):
    city_map = {
        "lahore": "Asia/Karachi",
        "peshawar": "Asia/Karachi",
        "new york": "America/New_York"
    }
    if city.lower() not in city_map:
        return f"Sorry, I don't know the timezone for {city}."
    
    tz = city_map[city.lower()]
    response = requests.get(f"http://worldtimeapi.org/api/timezone/{tz}")
    if response.status_code == 200:
        data = response.json()
        return f"The current time in {city.title()} is {data['datetime']}"
    else:
        return "Could not fetch time right now."

# Define the agent
class TimeAgent(adk.Agent):
    def __init__(self):
        super().__init__(name="TimeAgent")

    def handle(self, query):
        if "time" in query.lower():
            city = query.split("in")[-1].strip()
            return get_time(city)
        return "Ask me about the time in a city!"

# Run agent in terminal
if __name__ == "__main__":
    agent = TimeAgent()
    while True:
        user_input = input("You: ")
        print("Agent:", agent.handle(user_input))
