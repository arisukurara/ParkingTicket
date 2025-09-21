from classes import *

def main():
    # Scenario: A Car Is Parked Legally
    print('Scenario: A Car Is Parked Legally')
    car1 = ParkedCar("Toyota", "Camry", "Red", "XYZ123", 30)
    meter1 = ParkingMeter(40)
    officer1 = PoliceOfficer("John Doe", "5678")
    ticket1 = officer1.run_inspection(car1, meter1)
    print("No ticket issued." if not ticket1 else ticket1)
    print()
    # Scenario: A Car Is Parked Illegally (Less Than an Hour Over Time)
    print('Scenario: A Car Is Parked Illegally (Less Than an Hour Over Time)')
    car2 = ParkedCar("Honda", "Accord", "Blue", "ABC987", 70)
    meter2 = ParkingMeter(60)
    officer2 = PoliceOfficer("Jane Smith", "1234")
    ticket2 = officer2.run_inspection(car2, meter2)
    print("No ticket issued." if not ticket2 else ticket2)
    print()

    # Scenario: A Car Is Parked Illegally (Multiple Hours Over Time)
    print('Scenario: A Car Is Parked Illegally (Multiple Hours Over Time)')
    car3 = ParkedCar("Ford", "Mustang", "Black", "LMN456", 190)
    meter3 = ParkingMeter(60)
    officer3 = PoliceOfficer("James Brown", "4321")
    ticket3 = officer3.run_inspection(car3, meter3)
    print("No ticket issued." if not ticket3 else ticket3)
    print()

    # Scenario: Multiple Cars in a Parking Lot
    print('Scenario: Multiple Cars in a Parking Lot')
    officer4 = PoliceOfficer("Sarah Green", "9999")
    cars = [
        (ParkedCar("Nissan", "Altima", "Gray", "AAA111", 45), ParkingMeter(60)),
        (ParkedCar("Chevy", "Impala", "White", "BBB222", 30), ParkingMeter(30)),
        (ParkedCar("Kia", "Soul", "Yellow", "CCC333", 75), ParkingMeter(60)),
        (ParkedCar("Hyundai", "Elantra", "Silver", "DDD444", 95), ParkingMeter(60)),
        (ParkedCar("Dodge", "Charger", "Black", "EEE555", 240), ParkingMeter(60))
    ]
    for car, meter in cars:
        ticket = officer4.run_inspection(car, meter)
        print("No ticket issued." if not ticket else ticket)
        print()


if __name__ == "__main__":
    main()