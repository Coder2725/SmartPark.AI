import json
from pathlib import Path

class ParkingLot:
    def __init__(self):
        try:
            with open(Path(__file__).parent/"data.json", 'r+') as file:
                self.__dict = json.load(file)
                self.__cap = self.__dict['Total Capacity']
                self.__available = self.__dict['Available Slots']
                self.__used = self.__dict['Used Slots']
                self.__perc = self.__dict['Percentage Empty']
                
        except (FileNotFoundError, json.JSONDecodeError):
            print ("The database is not found, creating new database:-\n")
            while True:
                try:
                    self.__cap = int(input("Enter the total parking capacity of parking lot : "))
                    self.__available = int(input("Enter the number of free slots available in the parking lot : "))
                    self.__used = self.__cap - self.__available
                    self.__perc = (self.__available / self.__cap)*100
                    
                    if self.__cap <= 0 or self.__available < 0 or self.__available > self.__cap:
                        print ("\nInvalid input! Please enter a valid integer value\n")
                        continue
                    else:
                        break
                except ValueError:
                    print ("\nInvalid input! Please enter a valid integer value\n")
            
            self.__dict = {
                'Total Capacity': self.__cap,
                'Available Slots': self.__available,
                'Used Slots': self.__used,
                'Percentage Empty': self.__perc
            }
    
            with open(Path(__file__).parent / "data.json", 'w') as file:
                json.dump(self.__dict, file, indent = 2)
            
        
    def set_newJson(self):
        while True:
            sure = input("The previous data will be completely deleted and cannot be restored, are you sure??? [y/n] : ")
            if sure == 'n' or sure == 'N':
                print ("\nOperation cancelled successfully\n")
                return
            elif sure == 'y' or sure == 'Y':
                break
            else:
                print ('Invalid input!')

        Path(__file__).with_name('data.json').unlink(missing_ok= True)

        while True:
            try:
                self.__cap = int(input("Enter the total parking capacity of parking lot : "))
                self.__available = int(input("Enter the number of free slots available in the parking lot : "))
                self.__used = self.__cap - self.__available
                self.__perc = (self.__available / self.__cap)*100
                if self.__cap <= 0 or self.__available < 0 or self.__available > self.__cap:
                    print ("\nInvalid input! Please enter a valid integer value\n")
                    continue
                else:
                    break
            except ValueError:
                print ("Invalid input! Please enter a valid integer value")

        self.__dict = {
            'Total Capacity': self.__cap,
            'Available Slots': self.__available,
            'Used Slots': self.__used,
            'Percentage Empty': self.__perc
        }

        with open(Path(__file__).parent / "data.json", 'w') as file:
            json.dump(self.__dict, file, indent = 2)
            
        print ('Successfully created new database\n')

    def addNewCar(self):
        if self.__used < self.__cap:
            self.__available -= 1
            self.__used += 1
            self.__perc = (self.__available / self.__cap)*100
            
            self.__dict['Available Slots'] = self.__available
            self.__dict['Used Slots'] = self.__used
            self.__dict['Percentage Empty'] = self.__perc
            
            print ("\nCar parked successfully!")
            
            with open(Path(__file__).parent / "data.json", 'w') as file:
                json.dump(self.__dict, file, indent = 2)
        else:
            print ("\nOperation failed! No space left in parking lot\n")
            
        if self.__used == self.__cap:
            print ("The parking lot is now full!\n")
            
    def removeCar(self):
        if self.__used > 0:
            self.__used -= 1
            self.__available += 1
            self.__perc = (self.__available / self.__cap)*100
            
            self.__dict['Available Slots'] = self.__available
            self.__dict['Used Slots'] = self.__used
            self.__dict['Percentage Empty'] = self.__perc
            
            print ("\nCar Exit successfully!")
                        
            with open(Path(__file__).parent / "data.json", 'w') as file:
                json.dump(self.__dict, file, indent = 2)
        else:
            print("\nThere is no car in the parking lot!!\n")
            
        if self.__used == 0:
            print ("The parking lot is now empty!\n")
            
    def parkingStatus(self):
        with open(Path(__file__).parent/"data.json", 'r') as file:
            self.__dict = json.load(file)
            
        print (f'Total capacity = {self.__dict['Total Capacity']}')
        print (f'Used Slots = {self.__dict['Used Slots']}')
        print (f'Available Slots = {self.__dict['Available Slots']}')
        print (f'Percentage Empty = {self.__dict['Percentage Empty']:.2f}%')

print ("==Welcome to SmartPark.AI== \n")

parking = ParkingLot()

while True:
    print ('Enter the operation you want to perform:-')
    print ('1. A new car parked in parking lot')
    print ('2. A car exits the parking lot')
    print ('3. Print the current data of parking lot')
    print ('4. Set a new data from parking lot (Previous data will be lost!)')
    print ('5. Exit')
    
    try:
        userInp = int(input('Enter your choice: '))
    except ValueError:
        print ("Invalid input, try again")
        continue
    
    match userInp:
        case 1:
            parking.addNewCar()
        
        case 2:
            parking.removeCar()
            
        case 3:
            parking.parkingStatus()
            
        case 4:
            parking.set_newJson()
            
        case 5:
            print ("Thank you for visiting")
            break
        
        case _:
            print ("Invalid Input! Try again")
            continue