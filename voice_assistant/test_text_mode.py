"""
test_text_mode.py
Lets you test the ENTIRE pipeline (intent routing + all command handlers)
by typing instead of speaking. Useful for:
  - Development on a machine without a working microphone/PyAudio setup
  - Quickly demoing the assistant's logic in an interview without needing
    a quiet room or a mic
Run: python test_text_mode.py
"""

from speaker import Speaker
from intent_router import IntentRouter
import config


def main():
    speaker = Speaker()
    router = IntentRouter()

    print(f"--- {config.ASSISTANT_NAME} (text mode) ---")
    print("Type commands as if you were speaking them. Type 'exit' to quit.\n")

    speaker.say(f"Hi, I'm {config.ASSISTANT_NAME}. How can I help you?")

    while True:
        try:
            text = input("You: ").lower().strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        response = router.route(text)

        if response is None:
            continue
        if response == "__EXIT__":
            speaker.say("Goodbye!")
            break

        speaker.say(response)


if __name__ == "__main__":
    main()
