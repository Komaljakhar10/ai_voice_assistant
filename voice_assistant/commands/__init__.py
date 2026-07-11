"""
commands/__init__.py
This is the registry. To add a brand new command to the assistant:
  1. Create a new file in commands/ that subclasses BaseCommand.
  2. Import it below and add an instance to COMMAND_REGISTRY.
That's it — intent_router.py never needs to change.
"""

from commands.web_search import WebSearchCommand
from commands.open_website import OpenWebsiteCommand
from commands.open_app import OpenAppCommand
from commands.datetime_info import TimeCommand, DateCommand
from commands.wiki_qna import WikiQnACommand
from commands.notes import TakeNoteCommand
from commands.joke import JokeCommand

COMMAND_REGISTRY = [
    WebSearchCommand(),
    OpenWebsiteCommand(),
    OpenAppCommand(),
    TimeCommand(),
    DateCommand(),
    WikiQnACommand(),
    TakeNoteCommand(),
    JokeCommand(),
]
