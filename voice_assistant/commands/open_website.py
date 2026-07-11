"""
open_website.py
Handles: "open youtube", "open gmail", "open github", etc.
Uses a small lookup table so adding a new site is a one-line change.
"""

import webbrowser
from commands.base_command import BaseCommand

SITE_MAP = {
    "youtube": "https://www.youtube.com",
    "gmail": "https://mail.google.com",
    "github": "https://www.github.com",
    "linkedin": "https://www.linkedin.com",
    "leetcode": "https://leetcode.com",
    "wikipedia": "https://www.wikipedia.org",
    "google": "https://www.google.com",
}


class OpenWebsiteCommand(BaseCommand):
    def keywords(self):
        return ["open " + site for site in SITE_MAP]

    def execute(self, text: str) -> str:
        try:
            for site, url in SITE_MAP.items():
                if site in text:
                    webbrowser.open(url)
                    return f"Opening {site}"
            return "I don't know that website yet, but you can teach me by adding it to SITE_MAP."
        except Exception as e:
            return f"I couldn't open that website: {e}"
