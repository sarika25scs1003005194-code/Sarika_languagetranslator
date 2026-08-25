"""
CodeAlpha AI Internship - Task 1: Language Translation Tool
-------------------------------------------------------------
A desktop GUI (Tkinter) that lets a user type text, pick a source and
target language, and get a translation back using the free Google
Translate backend via the `deep-translator` library.

Features:
- Source & target language dropdowns (with "Auto Detect" for source)
- Translate button
- Copy-to-clipboard button
- Optional text-to-speech playback of the translated text (pyttsx3,
  works fully offline once installed)

Run:
    pip install -r requirements.txt
    python translator_gui.py

Note: translation requires an internet connection (it calls the
public Google Translate web endpoint under the hood).
"""

import tkinter as tk
from tkinter import ttk, messagebox

from deep_translator import GoogleTranslator

try:
    import pyttsx3
    TTS_AVAILABLE = True
except ImportError:
    TTS_AVAILABLE = False

# A useful subset of language codes supported by Google Translate.
# (deep-translator also exposes the full list programmatically via
#  GoogleTranslator().get_supported_languages(as_dict=True) if you want
#  to populate this automatically.)
LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en",
    "Hindi": "hi",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Chinese (Simplified)": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Arabic": "ar",
    "Russian": "ru",
    "Portuguese": "pt",
    "Bengali": "bn",
    "Tamil": "ta",
    "Telugu": "te",
    "Marathi": "mr",
    "Urdu": "ur",
    "Italian": "it",
}


class TranslatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("CodeAlpha - Language Translator")
        self.geometry("640x480")
        self.minsize(560, 420)
        self.configure(padx=16, pady=16)

        self._build_widgets()

    def _build_widgets(self):
        # --- Language selectors ---
        lang_frame = ttk.Frame(self)
        lang_frame.pack(fill="x", pady=(0, 8))

        ttk.Label(lang_frame, text="From:").grid(row=0, column=0, padx=4)
        self.source_lang = tk.StringVar(value="Auto Detect")
        ttk.Combobox(
            lang_frame, textvariable=self.source_lang,
            values=list(LANGUAGES.keys()), state="readonly", width=20
        ).grid(row=0, column=1, padx=4)

        ttk.Button(lang_frame, text="⇄", width=3, command=self._swap_languages)\
            .grid(row=0, column=2, padx=8)

        ttk.Label(lang_frame, text="To:").grid(row=0, column=3, padx=4)
        self.target_lang = tk.StringVar(value="Hindi")
        ttk.Combobox(
            lang_frame, textvariable=self.target_lang,
            values=[l for l in LANGUAGES if l != "Auto Detect"],
            state="readonly", width=20
        ).grid(row=0, column=4, padx=4)

        # --- Input text ---
        ttk.Label(self, text="Enter text:").pack(anchor="w")
        self.input_text = tk.Text(self, height=8, wrap="word")
        self.input_text.pack(fill="both", expand=True, pady=(0, 8))

        # --- Action buttons ---
        btn_frame = ttk.Frame(self)
        btn_frame.pack(fill="x", pady=(0, 8))
        ttk.Button(btn_frame, text="Translate", command=self.translate)\
            .pack(side="left")
        ttk.Button(btn_frame, text="Copy Result", command=self.copy_result)\
            .pack(side="left", padx=8)
        if TTS_AVAILABLE:
            ttk.Button(btn_frame, text="🔊 Speak Result", command=self.speak_result)\
                .pack(side="left")

        # --- Output text ---
        ttk.Label(self, text="Translation:").pack(anchor="w")
        self.output_text = tk.Text(self, height=8, wrap="word", state="disabled",
                                    background="#f4f4f4")
        self.output_text.pack(fill="both", expand=True)

    def _swap_languages(self):
        src, tgt = self.source_lang.get(), self.target_lang.get()
        if src == "Auto Detect":
            return  # can't swap into an auto-detect target
        self.source_lang.set(tgt)
        self.target_lang.set(src)

    def translate(self):
        text = self.input_text.get("1.0", "end").strip()
        if not text:
            messagebox.showwarning("Empty input", "Please enter some text to translate.")
            return

        src_code = LANGUAGES[self.source_lang.get()]
        tgt_code = LANGUAGES[self.target_lang.get()]

        try:
            translated = GoogleTranslator(source=src_code, target=tgt_code).translate(text)
        except Exception as e:
            messagebox.showerror("Translation failed",
                                  f"Could not translate text.\n\n{e}\n\n"
                                  "Check your internet connection and try again.")
            return

        self.output_text.config(state="normal")
        self.output_text.delete("1.0", "end")
        self.output_text.insert("1.0", translated)
        self.output_text.config(state="disabled")

    def copy_result(self):
        result = self.output_text.get("1.0", "end").strip()
        if not result:
            return
        self.clipboard_clear()
        self.clipboard_append(result)
        messagebox.showinfo("Copied", "Translation copied to clipboard.")

    def speak_result(self):
        result = self.output_text.get("1.0", "end").strip()
        if not result:
            return
        engine = pyttsx3.init()
        engine.say(result)
        engine.runAndWait()


if __name__ == "__main__":
    app = TranslatorApp()
    app.mainloop()
