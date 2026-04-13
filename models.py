class Asset:
    """Базовый класс для любого офисного имущества."""
    
    def __init__(self, asset_id, name, category="Общее"):
        self.asset_id = asset_id
        self.name = name
        self.category = category
        # Инкапсуляция: статус и владелец защищены (начинаются с __)
        self.__status = "Свободен"
        self.__assigned_to = None

    def assign_to_employee(self, employee_name):
        """Метод для выдачи предмета сотруднику."""
        self.__status = "Выдан"
        self.__assigned_to = employee_name

    def release(self):
        """Метод для возврата предмета на склад."""
        self.__status = "Свободен"
        self.__assigned_to = None

    # Геттеры для доступа к приватным атрибутам
    def get_status(self):
        return self.__status

    def get_assigned_employee(self):
        return self.__assigned_to

    def to_dict(self):
        """Превращает объект в словарь для сохранения в JSON."""
        return {
            "asset_id": self.asset_id,
            "name": self.name,
            "category": self.category,
            "status": self.__status,
            "assigned_to": self.__assigned_to
        }

    def __str__(self):
        """Красивый вывод объекта при печати через print()."""
        return f"[{self.asset_id}] {self.name} ({self.category}) | Статус: {self.__status}"


class ElectronicDevice(Asset):
    """Наследник для техники (ноутбуки, мониторы)."""
    
    def __init__(self, asset_id, name, serial_number):
        # Вызываем конструктор родителя
        super().__init__(asset_id, name, category="Электроника")
        self.serial_number = serial_number

    def to_dict(self):
        """Расширяем метод сохранения для учета серийного номера."""
        data = super().to_dict()
        data["serial_number"] = self.serial_number
        return data