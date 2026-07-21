from googletrans import Translator

class TranslationUtils:
    def __init__(self):
        self.translator = Translator()

    def translate_text(self, text: str, dest_language: str = 'hi') -> str:
        try:
            translation = self.translator.translate(text, dest=dest_language)
            return translation.text
        except Exception as e:
            raise Exception(f"Translation failed: {e}")