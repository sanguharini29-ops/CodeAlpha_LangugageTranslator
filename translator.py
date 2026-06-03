from googletrans import Translator

translator = Translator()

text = input("Enter Text: ")

translated = translator.translate(text, src='en', dest='te')

print("Translated Text:", translated.text)