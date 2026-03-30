import json
import os
from salary_module import get_bonus_percent, tr

FILE_NAME = "MyData.json"


# перевірка правильності даних
def is_valid_data(data):
    try:
        salary = float(data["salary"])
        experience = int(data["experience"])
        lang = data["lang"]

        if salary <= 0:
            return False

        if experience < 0 or experience > 70:
            return False

        if not isinstance(lang, str):
            return False

        return True
    except:
        return False


def read_data():
  
    if not os.path.exists(FILE_NAME):
        return None

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            data = json.load(f)

        if is_valid_data(data):
            return data
        else:
            return None
    except:
        return None

def write_data(data):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def input_data():

    while True:
        try:
            experience = int(input("Введіть стаж (роки): "))
            if 0 <= experience <= 70:
                break
            else:
                print("Помилка: стаж 0-70")
        except:
            print("Помилка вводу")

    while True:
        try:
            salary = float(input("Введіть зарплату: "))
            if salary > 0:
                break
            else:
                print("Помилка: зарплата > 0")
        except:
            print("Помилка вводу")

    lang = input("Введіть мову (uk/en): ").lower()

    return {
        "salary": salary,
        "experience": experience,
        "lang": lang
    }

def main():


    data = read_data()

    if data is None:
        data = input_data()
        write_data(data)
        print("Дані збережено у файл")
        return

    salary = data["salary"]
    experience = data["experience"]
    lang = data["lang"]

    if lang not in ["uk", "en"]:
        lang = "uk"

    percent = get_bonus_percent(experience)
    bonus = salary * percent / 100
    total = salary + bonus

    if lang == "uk":
        print("Мова: Українська")
        print(f"Зарплата: {salary} грн, Стаж: {experience} роки")
        print(f"Надбавка (%): {percent}%")
        print(f"Надбавка (грн): {bonus}")
        print(f"Всього: {total}")
    else:
        print("Language: English")
        print(f"Salary: {salary}, Experience: {experience} years")
        print(f"Bonus (%): {percent}%")
        print(f"Bonus: {bonus}")
        print(f"Total: {total}")


if __name__ == "__main__":
    main()