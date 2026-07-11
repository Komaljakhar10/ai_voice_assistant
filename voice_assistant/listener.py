"""
listener.py
Wraps the SpeechRecognition library. This is the ONLY file that talks to the
microphone. If tomorrow you swap Google's recognizer for Whisper or Vosk,
you only edit this file — nothing else in the pipeline needs to know.
"""

import speech_recognition as sr
import config


class Listener:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = config.ENERGY_THRESHOLD
        self.recognizer.pause_threshold = config.PAUSE_THRESHOLD
        self.microphone = sr.Microphone()

        # Calibrate once for ambient noise so recognition is more reliable
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)

    def listen(self):
        """
        Captures one spoken phrase and returns it as lowercase text.
        Returns None (not an exception) on timeout, unclear audio, or
        network failure — callers should treat None as "try again",
        not as a crash.
        """
        try:
            with self.microphone as source:
                print("Listening...")
                audio = self.recognizer.listen(
                    source,
                    timeout=config.LISTEN_TIMEOUT,
                    phrase_time_limit=config.PHRASE_TIME_LIMIT,
                )

            text = self.recognizer.recognize_google(audio)
            print(f"Heard: {text}")
            return text.lower().strip()

        except sr.WaitTimeoutError:
            # No speech detected within the timeout window
            return None
        except sr.UnknownValueError:
            # Speech was detected but could not be transcribed
            print("Sorry, I couldn't understand that.")
            return None
        except sr.RequestError as e:
            # Google API unreachable / no internet
            print(f"Speech service error: {e}")
            return None
        except Exception as e:
            # Catch-all so one bad audio frame never kills the whole assistant
            print(f"Unexpected listener error: {e}")
            return None
