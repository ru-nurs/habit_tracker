class Habit:
    def __init__(self, name, description, frequency, date):
        self.name = name
        self.description = description
        self.frequency = frequency
        self.date = date


def user_serializer(obj):
    if isinstance(obj, Habit):
        return {"name": obj.name, "description": obj.description, "frequency": obj.frequency, "date": obj.date}
        # Для других типов данных, которые могут вызвать ошибку,
        # вызываем стандартный обработчик
    raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")