from abc import ABC, abstractmethod


class Transport(ABC):
    TECHNICAL_STATUSES = {
        '1': 'готов к аренде',
        '2': 'на обслуживании',
        '3': 'в ремонте'
    }

    def __init__(self, id: int, technical_status: str) -> None:
        if technical_status not in Transport.TECHNICAL_STATUSES.values():
            raise ValueError(f'Некорректное техническое состояние: {technical_status}')

        self.__id = id
        self.__technical_status = technical_status

    @abstractmethod
    def calculate_ride_cost(self, ride_time: int, mileage: int = 0) -> int | float:
        pass
