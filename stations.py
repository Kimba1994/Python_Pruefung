class Station:
    amount_current = 0
    amount_problematic = 0
    amount_avaliable = 0

    def __init__(self, count_id, station_name, latitude, longitude, max_cap):
        self.station_id = count_id+1
        self.station_name = station_name
        self.coordinates = (latitude, longitude)
        self.max_capacity = max_cap

    def add_vehicle(self, count_km, battery_status):
        self.amount_current += 1
        if battery_status <= 15 or count_km >= 500:
            self.amount_problematic += 1
        else:
            self.amount_avaliable += 1

    def remove_vehicle(self, count_km, battery_status):
        self.amount_current -= 1
        if battery_status <= 15 or count_km >= 500:
            self.amount_problematic -= 1
        else:
            self.amount_avaliable -= 1

    def vehicle_charged(self):
        self.amount_avaliable += 1
        self.amount_problematic += 1