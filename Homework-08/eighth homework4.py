#محاسبه مصرف سوخت
def distance_travelled(speed:float,time:float)->float:
    """
    this function calculate the distance travelled between two given speed and time
    :param speed: speed of vehicle
    :param time: amount of time that the vehicle will take between two spots
    :return: the distance travel
    """
    return speed*time
def fuel_consumption(speed:float,time:float)->float:
    """
    this function calculate the fuel consumption
    :param speed: speed of vehicle
    :param time: amount of time that the vehicle will take between two spots
    :return: consumption of fuel that the vehicle will take between two spots
    """
    distance=distance_travelled(speed,time)
    consumption=distance*0.8
    return consumption
speed_vehicle=float(input("enter speed of vehicle: "))
time_vehicle=float(input("enter time of vehicle: "))
print(fuel_consumption(speed_vehicle,time_vehicle))