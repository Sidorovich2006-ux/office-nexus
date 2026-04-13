import storage
import utils
import exceptions
from models import Asset, ElectronicDevice

# функция для превращения словаря из JSON в объекты классов
def initialize_assets(raw_data):
    assets = {}
    for aid, info in raw_data.items():
        if "serial_number" in info:
            obj = ElectronicDevice(aid, info["name"], info["serial_number"])
        else:
            obj = Asset(aid, info["name"], info.get("category", "Общее"))
        
        # Восстанавливаем статус и владельца, если они были в JSON
        if info.get("status") == "Выдан":
            obj.assign_to_employee(info.get("assigned_to"))
        
        assets[aid] = obj
    return assets

@utils.log_action
def add_asset_ui(db):
    print("\n--- Добавление нового имущества ---")
    aid = input("Введите уникальный ID: ")
    if aid in db:
        print("Ошибка: Предмет с таким ID уже существует!")
        return

    name = input("Введите название: ")
    is_electronic = input("Это электроника? (y/n): ").lower() == 'y'

    if is_electronic:
        sn = input("Введите серийный номер: ")
        db[aid] = ElectronicDevice(aid, name, sn)
    else:
        cat = input("Введите категорию (например, Мебель): ")
        db[aid] = Asset(aid, name, cat)
    print("Предмет успешно добавлен!")

@utils.log_action
def assign_asset_ui(db):
    aid = input("\nВведите ID предмета для выдачи: ")
    try:
        if aid not in db:
            raise exceptions.AssetNotFoundError(aid)
        
        item = db[aid]
        if item.get_status() == "Выдан":
            raise exceptions.AssetAlreadyAssignedError(item.name, item.get_assigned_employee())
        
        emp_name = input(f"Кому выдаем '{item.name}'? ")
        item.assign_to_employee(emp_name)
        print(f"Успешно! {item.name} теперь у сотрудника {emp_name}.")
        
    except exceptions.OfficeNexusError as e:
        print(e.message)

def main():
    # 1. Загружаем данные из JSON
    raw_db = storage.load_data()
    db = initialize_assets(raw_db)

    while True:
        print("\n=== OFFICE NEXUS: СИСТЕМА УЧЕТА ===")
        print("1. Показать всё имущество")
        print("2. Добавить новый предмет")
        print("3. Выдать сотруднику")
        print("4. Вернуть на склад")
        print("5. Список свободных (Генератор)")
        print("6. Отчет по новым сотрудникам (Zip)")
        print("0. Выход и сохранение")

        choice = input("\nВыберите действие: ")

        if choice == "1":
            for item in db.values():
                print(item)

        elif choice == "2":
            add_asset_ui(db)

        elif choice == "3":
            assign_asset_ui(db)

        elif choice == "4":
            aid = input("Введите ID для возврата: ")
            if aid in db:
                db[aid].release()
                print("Предмет возвращен на склад.")
            else:
                print("ID не найден.")

        elif choice == "5":
            print("\n-- Доступно сейчас (Генератор в деле) --")
            # Превращаем объекты обратно в словари для работы утилиты
            db_as_dicts = {aid: obj.to_dict() for aid, obj in db.items()}
            for available in utils.get_available_assets(db_as_dicts):
                print(f"- {available['name']} (ID: {available['asset_id']})")

        elif choice == "6":
            names = input("Введите имена через запятую: ").split(",")
            ids = input("Введите ID предметов через запятую: ").split(",")
            utils.generate_assignment_report(names, ids)

        elif choice == "0":
            # Перед выходом превращаем объекты в словари для JSON
            data_to_save = {aid: obj.to_dict() for aid, obj in db.items()}
            storage.save_data(data_to_save)
            print("Данные сохранены. Работа завершена!")
            break
        else:
            print("Неверный ввод, попробуйте снова.")

if __name__ == "__main__":
    main()