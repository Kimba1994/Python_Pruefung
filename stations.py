class Station:
    amount_current = 0
    amount_problematic = 0
    amount_avaliable = 0

    def __init__(self, ID, latitude, longitude, max):
        self.statio_ID = ID
        self.coordinates = (latitude, longitude)
        self.max_capacity = max