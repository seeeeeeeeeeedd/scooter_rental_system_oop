from transport import Transport


class ElectricBicycle(Transport):
    BICYCLE_RATE = 12
    BICYCLE_MILEAGE_RATE = 6

    def __init__(self, id: int, technical_status: str) -> None:
        super().__init__(id, technical_status, self.BICYCLE_RATE)

    def calculate_ride_cost(self, ride_time: int, mileage: int) -> int | float:
        time_cost = ride_time * self.get_rate()
        mileage_cost = mileage * self.BICYCLE_MILEAGE_RATE
        ride_cost = time_cost + mileage_cost

        return ride_cost

    def get_type_title(self) -> str:
        return 'Электровелосипед'
