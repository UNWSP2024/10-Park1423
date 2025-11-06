##
# --Car Class--
# By Parker Jolly
# Description: A class to store some data about a car and a couple simple functions to call on it.
# Notes: IDK what year_model and make mean so I chose random stuff. ¯\_(ツ)_/¯
##

class Car():

    def __init__(self, year_model, make):
        # Declare inital variables
        self.__year_model = year_model
        self.__make = make
        self.__speed = 0

    def accelerate(self):
        # Increase speed by 5
        self.__speed += 5

    def brake(self):
        # Decrase speed by 5 and make sure we dont go below 0
        self.__speed -= 5
        if self.__speed < 0:
            self.__speed = 0

    def get_speed(self):
        # Return speed
        return self.__speed

# Create my car.
mycar = Car(1905, "toyota")

# Accelerate 5 times
for i in range(5):
    mycar.accelerate()

# Show speed
print(mycar.get_speed())

# Call brake and show speed
for i in range(5):
    mycar.brake()
    print(mycar.get_speed())