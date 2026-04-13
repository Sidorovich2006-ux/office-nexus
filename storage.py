import json
import os

FILE_NAME = "database.json"

def load_data():
    
    if not os.path.exists(FILE_NAME):
        return {}
    
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
            
    except json.JSONDecodeError:
        print("Внимание: Файл базы данных поврежден или пуст. Создана новая пустая база.")
        return {}

def save_data(data_dict):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data_dict, file, ensure_ascii=False, indent=4)