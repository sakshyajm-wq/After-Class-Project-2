temp = int(input("Enter the temperature in celcius"))
if temp <= 5:
    print("ITS FREEZING wear something thick and warm")
elif temp <=15 and temp>=6:
    print("its cold wear some warm clothes, but not too thick")
elif temp <=25 and temp>=16:
    print("The temp is moderate dont wear any warm clothes and dont wear any clothes which are too light")
elif temp <=30 and temp>=26:
    print("wear light clothes it is slightly hot")
else:
    ("It is very hot! get really light clothes!!")