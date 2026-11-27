from transport import Transport


class ElectricScooter(Transport):
    SCOOTER_RATE = 8

    def __init__(self, id: int, technical_status: str) -> None:
        super().__init__(id, technical_status, self.SCOOTER_RATE)

    def calculate_ride_cost(self, ride_time: int, mileage: int = 0) -> int | float:
        ride_cost = ride_time * self.get_rate()

        return ride_cost

    def get_type_title(self) -> str:
        return 'Электросамокат'