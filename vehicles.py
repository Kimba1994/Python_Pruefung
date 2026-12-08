class Vehicle:
    battery_status = 100
    # new empty dataframe ?

    def __init__(self, ID, type, station, status):
        self.vehicle_ID = ID
        self.vehicle_type = type
        # in constructor or fixed value for new vehicle (status=maintanence/station=none)
        self.statiion_ID = station
        self.vehicle_status = status



