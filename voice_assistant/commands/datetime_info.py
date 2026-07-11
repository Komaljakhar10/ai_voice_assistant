"""
datetime_info.py
Handles: "what time is it", "what's the date", "what day is it"
Simple, but a good handler to test the pipeline end-to-end with zero
external dependencies (no network, no subprocess).
"""

from datetime import datetime
from commands.base_command import BaseCommand


class TimeCommand(BaseCommand):
    def keywords(self):
        return ["what time", "current time", "tell me the time", "the time"]

    def execute(self, text: str) -> str:
        try:
            now = datetime.now().strftime("%I:%M %p")
            return f"It's {now}"
        except Exception as e:
            return f"I couldn't fetch the time: {e}"


class DateCommand(BaseCommand):
    def keywords(self):
        return ["what date", "today's date", "what day is it", "the date"]

    def execute(self, text: str) -> str:
        try:
            today = datetime.now().strftime("%A, %d %B %Y")
            return f"Today is {today}"
        except Exception as e:
            return f"I couldn't fetch the date: {e}"
