# AI Voice Assistant

A modular, exception-safe voice assistant built in Python. Speak a command,
it gets transcribed, routed to the right handler, executed, and the result
is spoken back to you.

## Architecture

```
   Microphone
       |
       v
  listener.py  (Speech-to-Text via SpeechRecognition + Google API)
       |
       v
  intent_router.py  (keyword-based routing to the right handler)
       |
       v
  commands/*.py  (one isolated, exception-safe handler per task type)
       |
       v
  speaker.py  (Text-to-Speech via pyttsx3)
       |
       v
   Speakers
```

**Why this structure, not one big script?**
Each stage only knows about its own job. `listener.py` doesn't know what a
"command" is — it just turns audio into text. `intent_router.py` doesn't
know how speech recognition works — it just matches text to a handler.
Each command handler doesn't know about speech at all — it just takes a
string in and returns a string out. This means:

- Swapping Google's STT for Whisper only touches `listener.py`.
- Adding a new capability (e.g. "set a reminder") means writing ONE new
  file in `commands/` and registering it in `commands/__init__.py` —
  nothing else changes.
- A crash in one handler (e.g. no internet for web search) can't take
  down the whole assistant, because every handler catches its own
  exceptions and `intent_router.py` has a safety-net try/except as backup.

## Task types implemented (8+)
1. Web search (`search for ...`, `google ...`)
2. Open a website (`open youtube`, `open github`, `open gmail`, ...)
3. Open a local application (`open notepad`, `open calculator`, ...)
4. Tell the current time
5. Tell the current date
6. Wikipedia Q&A (`who is ...`, `what is ...`, `tell me about ...`)
7. Take a note (saved with timestamp to `notes.txt`)
8. Tell a joke

## Setup

```bash
pip install -r requirements.txt
```

**Note on PyAudio:** on Windows, `pip install pyaudio` usually works directly.
On Mac, run `brew install portaudio` first. On Linux, run
`sudo apt-get install portaudio19-dev` first, then `pip install pyaudio`.

## Running it

**With a microphone:**
```bash
python main.py
```

**Without a microphone (text mode, for quick testing/demos):**
```bash
python test_text_mode.py
```

## Extending it (example)

To add a "tell me the weather" command:

1. Create `commands/weather.py`:
```python
from commands.base_command import BaseCommand

class WeatherCommand(BaseCommand):
    def keywords(self):
        return ["weather", "temperature outside"]

    def execute(self, text: str) -> str:
        try:
            # call a weather API here
            return "It's 28 degrees and sunny."
        except Exception as e:
            return f"I couldn't fetch the weather: {e}"
```

2. Register it in `commands/__init__.py`:
```python
from commands.weather import WeatherCommand
COMMAND_REGISTRY = [..., WeatherCommand()]
```

That's the entire change. No other file needs to be touched.

## Interview talking points

- **Design pattern used:** a lightweight command/registry pattern —
  `BaseCommand` defines the contract, `COMMAND_REGISTRY` is the list every
  handler registers itself in, and the router is agnostic to what's in it.
- **Fault tolerance:** three layers of exception handling — inside each
  handler, inside the router's dispatch call, and inside the main loop —
  so a single failure degrades gracefully instead of crashing the process.
- **Why keyword matching instead of an ML intent classifier:** for a
  fixed, small set of commands, keyword matching is transparent, fast,
  and has zero training cost — a reasonable engineering trade-off to
  call out if asked "why not use NLP here."
- **Known limitation to be upfront about:** keyword matching can misroute
  ambiguous phrasing (e.g. "what is" overlapping with date/time queries),
  which was an actual bug caught during testing and fixed by making
  handler keywords more specific — good story for "tell me about a bug
  you fixed."
