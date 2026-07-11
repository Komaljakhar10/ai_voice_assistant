"""
config.py
Central place for all tunable settings. Keeping these out of logic files
means you can change voice speed, pause thresholds, etc. without touching
any handler code — a small but interview-friendly separation of concerns.
"""

# --- Speech Recognition settings ---
ENERGY_THRESHOLD = 300          # mic sensitivity (lower = more sensitive)
PAUSE_THRESHOLD = 0.8           # seconds of silence before phrase is considered complete
LISTEN_TIMEOUT = 5              # max seconds to wait for speech to start
PHRASE_TIME_LIMIT = 8           # max seconds for a single phrase

# --- Text-to-Speech settings ---
TTS_RATE = 175                  # words per minute
TTS_VOLUME = 1.0                # 0.0 to 1.0

# --- Assistant identity ---
ASSISTANT_NAME = "Nova"

# --- Behavior ---
EXIT_KEYWORDS = ["exit", "quit", "stop", "goodbye", "shut down", "bye"]

NOTES_FILE = "notes.txt"
