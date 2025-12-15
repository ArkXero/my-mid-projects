#CLI program btw 


init_measurement = input("Enter your desired measurement (Distance, Volume, Mass/Weight, Temperature): \n")
if init_measurement.lower() == "distance":
    print
elif init_measurement.lower() == "volume":
    print("sigam")
elif init_measurement.lower() == "mass" or "weight" or "mass/weight":
    print
elif init_measurement.lower() == "temperture":
    print
else:
    raise Exception("Measurement not detected, please make sure the spelling is correct")