import tkinter as tk
from tkinter import ttk
from googletrans import Translator

translator = Translator()

languages = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta"
}

def translate_text():
    text = text_box.get("1.0", tk.END)

    src = languages[source_lang.get()]
    dest = languages[target_lang.get()]

    translated = translator.translate(
        text,
        src=src,
        dest=dest
    )

    output_label.config(text=translated.text)

root = tk.Tk()
root.title("Language Translator")
root.geometry("600x400")

tk.Label(root, text="Enter Text").pack()

text_box = tk.Text(root, height=5, width=50)
text_box.pack(pady=10)

tk.Label(root, text="Source Language").pack()

source_lang = ttk.Combobox(
    root,
    values=list(languages.keys())
)
source_lang.pack()
source_lang.set("English")

tk.Label(root, text="Target Language").pack()

target_lang = ttk.Combobox(
    root,
    values=list(languages.keys())
)
target_lang.pack()
target_lang.set("Telugu")

translate_btn = tk.Button(
    root,
    text="Translate",
    command=translate_text
)
translate_btn.pack(pady=10)

output_label = tk.Label(
    root,
    text="Translation will appear here",
    font=("Arial", 12),
    wraplength=500
)
output_label.pack(pady=20)

root.mainloop()