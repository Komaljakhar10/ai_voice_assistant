"""
speaker.py
Wraps pyttsx3. This is the ONLY file that talks to the TTS engine.
Same isolation principle as listener.py — swap engines here without
touching the rest of the pipeline.
"""

import pyttsx3
import config


class Speaker:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", config.TTS_RATE)
        self.engine.setProperty("volume", config.TTS_VOLUME)

    def say(self, text: str):
        """
        Speaks text aloud and prints it, so the assistant is usable/debuggable
        even with speakers muted or during headless testing.
        """
        if not text:
            return
        try:
            print(f"{config.ASSISTANT_NAME}: {text}")
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            # TTS failure should never crash the assistant — fall back to
            # text-only output.
            print(f"[TTS error, showing text only] {e}")
