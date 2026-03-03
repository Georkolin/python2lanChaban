import googletrans as gt

translator = gt.Translator()
def CodeLang(lang):
    lang = lang.lower()

    if lang in gt.LANGUAGES:
        return gt.LANGUAGES[lang]   

    for code, name in gt.LANGUAGES.items():
        if name == lang:
            return code             

    return "Мову не знайдено"

def TransLate(text, lang):
    lang = lang.lower()

    if lang not in gt.LANGUAGES:
        lang = CodeLang(lang)

    if lang not in gt.LANGUAGES:
        return "Помилка: невідома мова"

    result = translator.translate(text, dest=lang)
    return result.text

def LangDetect(txt):
    result = translator.detect(txt)
    language_code = result.lang
    confidence = result.confidence
    return language_code, confidence

text = input("Введіть текст: ")
target_lang = input("Введіть мову (назва або код): ")

detected_lang, conf = LangDetect(text)
print("Мова тексту:", detected_lang)
print("Confidence:", conf)

translated = TransLate(text, target_lang)
print("Переклад:")
print(translated)
