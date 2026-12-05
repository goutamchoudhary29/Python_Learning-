traffic = input("Enter the traffic light color (red, yellow, green): ").lower().upper()
if traffic == "RED":
    print("Stop the vehicle")
elif traffic == "YELLOW":
    print("Get ready to move")
elif traffic == "GREEN":
    print("Move the vehicle")
else:
    print("Invalid traffic light color")