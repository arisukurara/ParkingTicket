import math

class ParkedCar:

    def __init__(self, make:str, model:str, color:str, license_number:str, minutes_parked: int = 60):

        self.make = make
        self.model = model
        self.color = color
        self.license_number = license_number
        self.__minutes_parked = minutes_parked

    @property
    def minutes_parked(self):
        return self.__minutes_parked

    @minutes_parked.setter
    def minutes_parked(self, minutes):
        if minutes >= 0:
            self.__minutes_parked = minutes
        else:
            raise ValueError("Minutes must be non-negative.")

    def __str__(self):
        return (f"{self.color} {self.make} {self.model} "
                f"(License: {self.license_number}, "
                f"Parked: {self.minutes_parked} min)")

class ParkingMeter:
    
    def __init__(self, minutes_purchased: int = 60):
        self.__minutes_purchased = minutes_purchased

    @property
    def minutes_purchased(self):
        return self.__minutes_purchased

    @minutes_purchased.setter
    def minutes_purchased(self, minutes):
        if minutes >= 1:
            self.__minutes_purchased = minutes
        else:
            raise ValueError("Minutes purchased must be positive.")

class ParkingTicket:
    
    def __init__(self, car, officer_name:str, badge_number:str, illegalMinutes:int, fine:int = 25):
        self.car = car
        self.officer_name = officer_name
        self.badge_number = badge_number
        self.illegalMinutes = illegalMinutes
        self.fine = fine

    def calculate_fine(illegalMinutes):
        return 25 + max(0, math.ceil(illegalMinutes / 60) - 1) * 10

    def __str__(self):
        return (f"Parking Ticket\n"
                f"Car: {self.car.color} {self.car.make} {self.car.model} "
                f"(License: {self.car.license_number})\n"
                f"Officer: {self.officer_name} (Badge {self.badge_number})\n"
                f"Illegal Minutes: {self.illegalMinutes}\n"
                f"Fine: ${self.fine:.2f}\n")

class PoliceOfficer:
    def __init__(self, name:str, badge_number:str):
        self.name = name
        self.badge_number = badge_number

    def run_inspection(self, car, meter):
        if car.minutes_parked > meter.minutes_purchased:
            illegalMinutes = car.minutes_parked - meter.minutes_purchased
            fine = ParkingTicket.calculate_fine(illegalMinutes)
            return ParkingTicket(car, self.name, self.badge_number, illegalMinutes, fine)
        else:
            return None
