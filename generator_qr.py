import qrcode

places = ["Entrance", "Stairs", "Floor1", "ConferenceRoom", "Lab", "Washroom"]

for place in places:
    img = qrcode.make(place)
    img.save(f"{place}.png")