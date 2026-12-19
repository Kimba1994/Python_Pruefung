import pandas as pd

class System:
    count_vehicle_id = 0 #TODO: id an dataframe basis anpassen
    count_station_id = 123 #TODO: id an dataframe basis anpassen
    vehicle_data = pd.DataFrame()
    station_data = pd.DataFrame()

    def new_sation (self, count_station_id, station_name, latitude, longitude, max_cap):
        self.count_station_id +=1
        # TODO new row in dataframe
        self.save_station_data()
        pass
    def new_vehicle (self, count_vehicle_id):
        self.count_vehicle_id +=1
        # TODO new row in dataframe
        self.save_vehicle_data()
        pass

    def delete_vehicle (self, vehicle_id):
        # TODO change status to deleted
        self.save_vehicle_data()
        pass
    def delete_station (self, station_id):
        # TODO only possible if station.amount_current == 0
        # TODO delete row in dataframe
        self.save_station_data()
        pass

    def vehicle_set_inspection (self, vehicle_id):
        temp_mask = self.vehicle_data["vehicle_id"] == vehicle_id
        if temp_mask:
            self.vehicle_data.loc[temp_mask, "status"] = "workshop"
        else:
            # TODO error handling   raise?
            pass
        self.saving()


    def vehicle_set_transport (self, vehicle_id, destination):
        temp_mask = self.vehicle_data["vehicle_id"] == vehicle_id
        if temp_mask:
            if destination == "workshop":
                self.vehicle_data.loc[temp_mask, ["status","station"]] = ["transport_to_workshop", "0"]
            if destination == "station":
                self.vehicle_data.loc[temp_mask, ["status", "station"]] = ["transport_to_station","0"]
        else:
            # TODO error handling
            pass
        self.saving()

    def vehicle_set_station (self, station_id, vehicle_id):
        temp_mask = self.vehicle_data["vehicle_id"] == vehicle_id
        if temp_mask:
            self.vehicle_data.loc[temp_mask, ["status", "station"]] = ["available", station_id]
        else:
            # TODO error handling
            pass
        self.saving()


    def saving (self):
        self.save_vehicle_data()
        self.save_station_data()

    def save_vehicle_data (self):
        self.vehicle_data.to_csv("data/vehicles.csv")
        pass
    def save_station_data (self):
        self.station_data.to_csv("data/stations.csv")
        pass
    def load_vehicle_data (self):
        self.vehicle_data = pd.read_csv("data/vehicles.csv")
    def load_station_data (self):
        self.station_data = pd.read_csv("data/stations.csv")

    def search (self): # Filter: wonach filter? welches dataframe?
        pass
    def sort (self): # wonach? und welches dataframe?
        pass