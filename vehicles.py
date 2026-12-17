class Vehicle:
    battery_status = 100
    statiion_ID = 0
    vehicle_status = ("maintenance")
    # new empty dataframe ?

    def __init__(self, ID, type):
        self.vehicle_ID = ID
        self.vehicle_type = type