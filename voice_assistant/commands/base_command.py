"""
base_command.py
Every command handler inherits from BaseCommand. This gives the whole
system a consistent contract:
  - keywords():  what trigger words route to this handler
  - execute():   what actually runs, given the full spoken text
  - execute() must NEVER let an exception escape — each handler is
    responsible for catching its own errors and returning a spoken-friendly
    message instead. This is what makes one broken command (say, no
    internet for web search) not take down the whole assistant.
"""

from abc import ABC, abstractmethod


class BaseCommand(ABC):
    @abstractmethod
    def keywords(self) -> list:
        """Return a list of trigger words/phrases for this command."""
        raise NotImplementedError

    @abstractmethod
    def execute(self, text: str) -> str:
        """
        Run the command given the full recognized speech text.
        Must return a string to be spoken back to the user.
        Must catch its own exceptions internally.
        """
        raise NotImplementedError
