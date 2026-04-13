class OfficeNexusError(Exception):
    """Базовый класс для всех ошибок в нашем приложении."""
    pass

class AssetNotFoundError(OfficeNexusError):
    """Вызывается, когда предмет с указанным ID не найден в базе."""
    def __init__(self, asset_id):
        self.message = f"Ошибка: Предмет с ID '{asset_id}' не найден."
        super().__init__(self.message)

class AssetAlreadyAssignedError(OfficeNexusError):
    """Вызывается, когда предмет пытаются выдать, а он уже занят."""
    def __init__(self, asset_name, employee):
        self.message = f"Ошибка: '{asset_name}' уже закреплен за сотрудником {employee}."
        super().__init__(self.message)

class InvalidDataError(OfficeNexusError):
    """Вызывается при вводе некорректных данных (например, пустых полей)."""
    pass