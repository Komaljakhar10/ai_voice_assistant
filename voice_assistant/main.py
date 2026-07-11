"""
main.py
Entry point. Ties together: Listener (STT) -> IntentRouter -> Speaker (TTS)
in a simple loop. This file has almost no logic on purpose — all the real
work lives in the modules it imports, which is what makes the codebase
easy to explain and extend.
"""

from listener import Listener
from speaker import Speaker
from intent_router import IntentRouter
import config


def main():
    speaker = Speaker()

    try:
        listener = Listener()
    except OSError as e:
        # Most common cause: no microphone available on this machine
        print(f"Could not access a microphone: {e}")
        print("Tip: run 'python -m speech_recognition' to list available mic indices.")
        return

    router = IntentRouter()

    speaker.say(f"Hi, I'm {config.ASSISTANT_NAME}. How can I help you?")

    while True:
        try:
            text = listener.listen()
            response = router.route(text)

            if response is None:
                continue  # nothing heard, just listen again

            if response == "__EXIT__":
                speaker.say("Goodbye!")
                break

            speaker.say(response)

        except KeyboardInterrupt:
            speaker.say("Shutting down. Goodbye!")
            break
        except Exception as e:
            # Top-level safety net: whatever happens, the assistant keeps
            # running instead of crashing on one bad interaction.
            print(f"Unexpected error in main loop: {e}")
            speaker.say("Sorry, something went wrong there. Let's try again.")


if __name__ == "__main__":
    main()
