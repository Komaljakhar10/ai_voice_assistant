"""
wiki_qna.py
Handles: "who is <person>", "what is <thing>", "tell me about <topic>"
Uses Wikipedia's API for short factual answers. Requires the `wikipedia`
package (see requirements.txt).
"""

import wikipedia
from commands.base_command import BaseCommand


class WikiQnACommand(BaseCommand):
    def keywords(self):
        return ["who is", "what is", "tell me about"]

    def execute(self, text: str) -> str:
        query = text
        for trigger in ["who is", "what is", "tell me about"]:
            query = query.replace(trigger, "")
        query = query.strip()

        if not query:
            return "Who or what would you like to know about?"

        try:
            summary = wikipedia.summary(query, sentences=2)
            return summary
        except wikipedia.exceptions.DisambiguationError as e:
            options = ", ".join(e.options[:3])
            return f"That could mean a few things, like {options}. Could you be more specific?"
        except wikipedia.exceptions.PageError:
            return f"I couldn't find anything about {query}."
        except Exception as e:
            return f"I ran into a problem looking that up: {e}"
