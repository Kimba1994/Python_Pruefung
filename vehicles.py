from enum import Enum


class Status (Enum):
    AVAILABLE = "available"
    IN_USE = "in_use"
    NEED_ATTENTION = "need_attention"
    TRANSPORT_TO_STATION = "transport_to_station"
    TRANSPORT_TO_WORKSHOP = "transport_to_workshop"
    WORKSHOP = ("workshop")
    READY_TO_DELIVER = "ready_to_deliver"
    DELETED = ("deleted")


class Vehicle:
    battery_status = 100
    statiion_ID = 0
    vehicle_status = ("workshop")
    count_km = 0
    count_inspections = 0


    def __init__(self, count_id):
        self.vehicle_id = count_id+1

    def change_station (self, new_station, count_station_id):
        if new_station == 0 or 101 <= new_station <= count_station_id:
            self.station_id = new_station

    def change_status (self, new_status):
        if new_status in Status:
            self.vehicle_status = new_status

    def  charged_battery (self):
        self.charged_battery = 100

    def reset_count_km (self):
        self.count_km = 0

    def set_count_inspections (self):
        self.count_inspections += 1