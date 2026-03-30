# Функція визначає відсоток надбавки за стаж
def get_bonus_percent(experience):
    if 2 <= experience < 5:
        return 2
    elif 5 <= experience <= 10:
        return 5
    elif experience > 10:
        return 10
    else:
        return 0


def tr(lang, key):

    translations = {
        "uk": {
            "language": "Мова",
            "ukrainian": "Українська",
            "english": "Англійська",
            "salary": "Зарплата",
            "experience": "Стаж",
            "years": "роки",
            "bonus_percent": "Надбавка (%)",
            "bonus_amount": "Надбавка (грн)",
            "total": "Всього"
        },
        "en": {
            "language": "Language",
            "ukrainian": "Ukrainian",
            "english": "English",
            "salary": "Salary",
            "experience": "Experience",
            "years": "years",
            "bonus_percent": "Bonus (%)",
            "bonus_amount": "Bonus (UAH)",
            "total": "Total"
        }
    }

    if lang not in translations:
        lang = "uk"

    return translations[lang].get(key, key)