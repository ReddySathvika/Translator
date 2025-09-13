pip install googletrans==4.0.0-rc1
# Language Translation using Google Translate API

from googletrans import Translator

# 1. Initialize the translator
translator = Translator()

# 2. Input text
text = "Hello, how are you?"

# 3. Translate text (example: English → French)
translated = translator.translate(text, src="en", dest="fr")

# 4. Output
print("Original Text:", text)
print("Translated Text:", translated.text)
print("Source Language:", translated.src)
print("Target Language:", translated.dest)
