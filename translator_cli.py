"""
Simple command-line version of the translator (useful for quick tests
or environments without a display / Tkinter support).

Usage:
    python translator_cli.py
"""

from deep_translator import GoogleTranslator


def main():
    print("CodeAlpha Language Translator (CLI)")
    print("Type 'quit' to exit.\n")

    while True:
        text = input("Text to translate: ").strip()
        if text.lower() == "quit":
            break
        if not text:
            continue

        target = input("Target language code (e.g. hi, fr, es, ja): ").strip() or "en"

        try:
            result = GoogleTranslator(source="auto", target=target).translate(text)
            print(f"-> {result}\n")
        except Exception as e:
            print(f"Translation failed: {e}\n")


if __name__ == "__main__":
    main()
