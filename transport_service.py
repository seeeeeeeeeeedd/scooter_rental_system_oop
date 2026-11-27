from transport import Transport


class TransportService:
    def __init__(self):
        self.__transport = {}

    def get_transport(self) -> dict[int, Transport]:
        return self.__transport

    def add_transport(self, transport: Transport) -> bool:
        transport_id = transport.get_id()
        if transport_id in self.__transport:
            return False
        self.__transport[transport_id] = transport

        return True
