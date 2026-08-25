# CodeAlpha_LanguageTranslator

**CodeAlpha AI Internship — Task 1: Language Translation Tool**

A desktop GUI app (Tkinter) for translating text between languages
using the free Google Translate backend via `deep-translator`.

## Features

- Enter text and pick a source language (or Auto Detect) and target language
- Translate button sends text to the translation backend and displays the result
- Swap (⇄) button to quickly flip source/target languages
- Copy Result button to copy the translation to your clipboard
- Optional 🔊 Speak Result button (text-to-speech via `pyttsx3`)

## Setup

```bash
pip install -r requirements.txt
```

> Note: Tkinter usually ships with Python on Windows/macOS. On Linux
> you may need to install it separately, e.g.:
> `sudo apt install python3-tk`

## Run

GUI version:
```bash
python translator_gui.py
```

Command-line version (no display needed):
```bash
python translator_cli.py
```

## Requirements

- Internet connection (translation calls a live web service)
- Python 3.8+

## Files

- `translator_gui.py` — main Tkinter GUI application
- `translator_cli.py` — lightweight command-line version for quick testing
- `requirements.txt` — dependencies

## Notes

- Language codes follow Google Translate's convention (`en`, `hi`, `fr`, `es`, `ja`, `zh-CN`, etc.).
  You can list all supported languages programmatically with:
  ```python
  from deep_translator import GoogleTranslator
  print(GoogleTranslator().get_supported_languages(as_dict=True))
  ```
