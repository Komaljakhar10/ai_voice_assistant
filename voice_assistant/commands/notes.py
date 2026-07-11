"""
notes.py
Handles: "take a note <content>", "remember that <content>"
Appends timestamped notes to a local text file. Good example of a
handler that does file I/O and must handle permission/disk errors
gracefully.
"""

from datetime import datetime
from commands.base_command import BaseCommand
import config


class TakeNoteCommand(BaseCommand):
    def keywords(self):
        return ["take a note", "remember that", "note down"]

    def execute(self, text: str) -> str:
        content = text
        for trigger in ["take a note", "remember that", "note down"]:
            content = content.replace(trigger, "")
        content = content.strip()

        if not content:
            return "What would you like me to note down?"

        try:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
            with open(config.NOTES_FILE, "a", encoding="utf-8") as f:
                f.write(f"[{timestamp}] {content}\n")
            return "Got it, I've saved that note."
        except (IOError, OSError) as e:
            return f"I couldn't save the note: {e}"
