import datetime

def log_action(func):
    """
    Декоратор для аудита действий.
    Записывает в файл history.log, какая функция была вызвана и когда.
    """
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        
        # Получаем текущее время
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        

        log_entry = f"[{timestamp}] Выполнено действие: {func.__name__}\n"
        
        
        with open("history.log", "a", encoding="utf-8") as f:
            f.write(log_entry)
            
        return result
    return wrapper

def get_available_assets(assets_dict):
    """
    Генератор для получения списка только свободных предметов.
    Экономит память, не создавая новый огромный список.
    """
    for asset_id, data in assets_dict.items():
        if data.get("status") == "Свободен":
            yield data

def generate_assignment_report(names, items):
    """
    Использование функции zip для создания быстрого отчета 
    о распределении техники между новыми сотрудниками.
    """
    print("--- Отчет о распределении ---")
    # zip объединяет два списка в пары
    for name, item in zip(names, items):
        print(f"Сотрудник: {name} <---> Предмет: {item}")
    print("----------------------------")