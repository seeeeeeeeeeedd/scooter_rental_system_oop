from transport import Transport


class TransportService:
    def __init__(self):
        self.__transport = {}

    def get_transport(self) -> dict[int, Transport]:
        return self.__transport

    def add_transport(self, transport: Transport) -> bool:
        if not isinstance(transport, Transport):
            return False

        transport_id = transport.get_id()

        if transport_id in self.__transport:
            return False
        self.__transport[transport_id] = transport

        return True

    def calculate_transport_ride_cost(self, transport_id: int, ride_time: int, mileage: int = 0) -> int | float:
        current_transport = self.__transport[transport_id]
        ride_cost = current_transport.calculate_ride_cost(ride_time, mileage)

        return ride_cost

    def change_transport_status(self, transport_id: int, status: str) -> None:
        current_transport = self.__transport[transport_id]
        current_transport.change_technical_status(status)
