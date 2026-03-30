import json
import os
from salary_module import get_bonus_percent, translate_text

FILE_NAME = "MyData.json"

# функція перевіряє, чи правильні дані у файлі
def is_valid_data(data):
    try:
        salary = float(data["salary"])
        experience = int(data["experience"])
        lang = str(data["lang"]).lower()

        if salary <= 0:
            return False
        
        if experience < 0:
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
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)

     
        if is_valid_data(data):
            return data
        else:
            return None
    except:
        return None

def write_data(data):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

def input_data():
  
    while True:
        try:
            experience = int(input("Введіть стаж роботи (роки): "))
            if experience >= 0:
                break
            else:
                print("Помилка: стаж не може бути від'ємним.")
        except:
            print("Помилка: введіть ціле число.")

    while True:
        try:
            salary = float(input("Введіть заробітну плату: "))
            if salary > 0:
                break
            else:
                print("Помилка: зарплата має бути більшою за 0.")
        except:
            print("Помилка: введіть число.")

    lang = input("Введіть мову інтерфейсу (uk/en): ").lower()

  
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
        print("Дані збережено у файл MyData.json")
        print("Запустіть програму ще раз для отримання результату.")
        return

    salary = float(data["salary"])
    experience = int(data["experience"])
    lang = str(data["lang"]).lower()

    
    if lang not in ["uk", "en"]:
        lang = "uk"

    bonus_percent = get_bonus_percent(experience)

    bonus_amount = salary * bonus_percent / 100

    total_salary = salary + bonus_amount

    line1 = "Результат обчислення:"
    line2 = f"Стаж роботи: {experience} років"
    line3 = f"Заробітна плата: {salary:.2f} грн"
    line4 = f"Відсоток надбавки: {bonus_percent}%"
    line5 = f"Сума надбавки: {bonus_amount:.2f} грн"
    line6 = f"Загальна сума до виплати: {total_salary:.2f} грн"

    if lang == "en":
        line1 = translate_text(line1, "en")
        line2 = translate_text(line2, "en")
        line3 = translate_text(line3, "en")
        line4 = translate_text(line4, "en")
        line5 = translate_text(line5, "en")
        line6 = translate_text(line6, "en")

    print(line1)
    print(line2)
    print(line3)
    print(line4)
    print(line5)
    print(line6)

if __name__ == "__main__":
    main()