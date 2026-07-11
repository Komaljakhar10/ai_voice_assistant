"""
web_search.py
Handles: "search for <query>", "google <query>", "look up <query>"
"""

import webbrowser
from commands.base_command import BaseCommand


class WebSearchCommand(BaseCommand):
    def keywords(self):
        return ["search for", "search", "google", "look up"]

    def execute(self, text: str) -> str:
        try:
            query = text
            for trigger in ["search for", "search", "google", "look up"]:
                query = query.replace(trigger, "")
            query = query.strip()

            if not query:
                return "What would you like me to search for?"

            url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            webbrowser.open(url)
            return f"Here's what I found for {query}"

        except Exception as e:
            return f"I ran into a problem opening the browser: {e}"
