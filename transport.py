from abc import ABC, abstractmethod


class Transport(ABC):
    TECHNICAL_STATUSES = {
        '1': 'готов к аренде',
        '2': 'на обслуживании',
        '3': 'в ремонте'
    }

    def __init__(self, id: int, technical_status: str, rate: int) -> None:
        if technical_status not in Transport.TECHNICAL_STATUSES.values():
            raise ValueError(f'Некорректное техническое состояние: {technical_status}')

        self.__id = id
        self.__technical_status = technical_status
        self.__rate = rate

    @abstractmethod
    def calculate_ride_cost(self, ride_time: int, mileage: int = 0) -> int | float:
        pass

    @abstractmethod
    def get_type_title(self) -> str:
        pass

    def change_technical_status(self, new_status: str) -> None:
        if new_status not in self.TECHNICAL_STATUSES.values():
            raise ValueError(f'Некорректное техническое состояние: {new_status}')
        self.__technical_status = new_status

    def get_rate(self) -> int:
        return self.__rate

    def get_id(self) -> int:
        return self.__id

    def get_technical_status(self) -> str:
        return self.__technical_status
