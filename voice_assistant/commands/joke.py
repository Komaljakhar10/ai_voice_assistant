"""
joke.py
Handles: "tell me a joke", "make me laugh"
Deliberately trivial handler — useful in interviews to show the registry
pattern scales to ANY new capability without touching the router.
"""

import random
from commands.base_command import BaseCommand

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "Why did the developer go broke? Because they used up all their cache.",
    "I would tell you a UDP joke, but you might not get it.",
    "There are 10 types of people: those who understand binary, and those who don't.",
]


class JokeCommand(BaseCommand):
    def keywords(self):
        return ["tell me a joke", "make me laugh", "joke"]

    def execute(self, text: str) -> str:
        try:
            return random.choice(JOKES)
        except Exception as e:
            return f"I forgot my jokes: {e}"
