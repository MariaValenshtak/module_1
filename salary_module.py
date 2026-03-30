from deep_translator import GoogleTranslator


# функція визначає відсоток надбавки за стаж
def get_bonus_percent(experience):
    if 2 <= experience < 5:
        return 2
    elif 5 <= experience <= 10:
        return 5
    elif experience > 10:
        return 10
    else:
        return 0


def translate_text(text, lang):
    try:
    
        if lang == "uk":
            return text

        if lang == "en":
            return GoogleTranslator(source="uk", target="en").translate(text)

        return text

    except:
     
        return text