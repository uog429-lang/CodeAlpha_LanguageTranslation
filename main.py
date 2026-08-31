import tkinter as tk
from tkinter import ttk
from deep_translator import GoogleTranslator

LANGUAGES = {
    "Arabic": "ar",
    "Chinese": "zh-CN",
    "French": "fr",
    "German": "de",
    "Greek": "el",
    "Hindi": "hi",
    "Italian": "it",
    "Japanese": "ja",
    "Korean": "ko",
    "Russian": "ru",
    "Spanish": "es",
    "Turkish": "tr",
    "Urdu": "ur"
}

def perform_translation(event=None):
    user_text = text_input.get()
    
    if user_text.strip() == "":
        result_label.config(text="Please enter some text!", fg="red")
        return
    
    try:
        
        typed_lang = language_dropdown.get().strip().lower()
        matched_language = None
        
        
        for lang in LANGUAGES:
            if lang.lower().startswith(typed_lang):
                matched_language = lang
                break # Stop searching once we find a match!
        
        
        if matched_language is None:
            result_label.config(text="Language not found!", fg="red")
            return

        language_dropdown.set(matched_language)
        
        # Get the secret code for the matched language

        target_code = LANGUAGES[matched_language]
        
        result_label.config(text="Translating...", fg="black")
        window.update() 
        
        translated_text = GoogleTranslator(source='auto', target=target_code).translate(user_text)
        
        result_label.config(text=translated_text, fg="blue")
        
    except Exception as e:
        result_label.config(text="Error: Could not translate.", fg="red")



window = tk.Tk()
window.title("My AI Translator")
window.geometry("400x350")

title_label = tk.Label(window, text="Welcome to the Translator!", font=("Arial", 16))
title_label.pack(pady=10)

text_input = tk.Entry(window, width=40, font=("Arial", 14))
text_input.pack(pady=10)


text_input.bind('<Return>', perform_translation)

sorted_languages = sorted(list(LANGUAGES.keys()))

language_dropdown = ttk.Combobox(window, values=sorted_languages, font=("Arial", 12))
language_dropdown.set("Urdu") 
language_dropdown.pack(pady=10)


language_dropdown.bind('<Return>', perform_translation)

translate_button = tk.Button(window, text="Translate", command=perform_translation)
translate_button.pack(pady=10)

result_label = tk.Label(window, text="", font=("Arial", 16), fg="blue")
result_label.pack(pady=20)

window.mainloop()