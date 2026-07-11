"""
intent_router.py
This is the "brain" that decides WHICH handler should run for a given
piece of recognized speech. Deliberately simple (keyword matching) rather
than a full NLU model — for a resume project the point is a clean,
extensible architecture, not state-of-the-art intent classification.
Swapping this for an ML classifier later only means changing route(),
nothing else in the pipeline.
"""

from commands import COMMAND_REGISTRY
import config


class IntentRouter:
    def __init__(self):
        self.registry = COMMAND_REGISTRY

    def route(self, text: str) -> str:
        """
        Given recognized speech text, find the best-matching handler and
        run it. Returns the string to be spoken back.
        """
        if text is None:
            return None  # nothing was heard — caller should just loop again

        text = text.lower().strip()

        if any(word in text for word in config.EXIT_KEYWORDS):
            return "__EXIT__"

        best_match = None
        best_match_len = 0

        # Pick the LONGEST matching keyword across all handlers, so
        # "open youtube" (open_website) wins over a generic "open"
        # (open_app) if both partially match.
        for handler in self.registry:
            for keyword in handler.keywords():
                if keyword in text and len(keyword) > best_match_len:
                    best_match = handler
                    best_match_len = len(keyword)

        if best_match is None:
            return "I didn't catch a command I know. Try asking me to search, open something, or tell you the time."

        try:
            return best_match.execute(text)
        except Exception as e:
            # Final safety net: even if a handler forgets to catch its own
            # exception, the assistant itself never crashes.
            return f"Something went wrong running that command: {e}"
