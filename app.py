from navigator import SmartNavigator
from crowd_model import CrowdBrain
from qr_scanner import scan_qr
from voice import VoiceGuide
from map_data import zones
from datetime import datetime

def main():
    print("🧭 NavGuide AI Started\n")

    nav = SmartNavigator()
    crowd_ai = CrowdBrain()
    voice = VoiceGuide()

    # Scan QR to get start location
    start = scan_qr()

    if not start:
        print("QR scan failed")
        return

    # Clean input (FIXED)
    start = start.strip()

    end = input("Enter destination: ").strip()
    if not end:
        print("Invalid destination")
        return

    now = datetime.now()

    # Predict crowd
    crowd_data = {}
    for place, zone in zones.items():
        crowd = crowd_ai.predict(now.hour, zone)
        crowd_data[place] = crowd

    # Update graph weights
    nav.update_weights(crowd_data)

    try:
        path = nav.find_path(start, end)
    except ValueError as e:
        print(e)
        return

    print("\n📍 Path:", " -> ".join(path))

    # Voice navigation
    voice.guide(path)


if __name__ == "__main__":
    main()