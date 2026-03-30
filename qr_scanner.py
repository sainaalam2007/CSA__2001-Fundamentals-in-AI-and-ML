import cv2

# List of valid places (same as your map_data.py)
VALID_PLACES = ["Entrance", "Stairs", "Floor1", "ConferenceRoom", "Lab", "Washroom"]

def scan_qr():
    cap = cv2.VideoCapture(0)
    detector = cv2.QRCodeDetector()

    print("📷 Scan QR Code...")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        data, _, _ = detector.detectAndDecode(frame)

        if data:
            data = data.strip()
            print("🔍 Raw QR Data:", data)

            # ✅ CLEAN + MATCH VALID LOCATION
            for place in VALID_PLACES:
                if place.lower() in data.lower():
                    print("📍 Clean Location:", place)
                    cap.release()
                    cv2.destroyAllWindows()
                    return place

            # ❌ If no valid match found
            print("❌ Invalid QR Code. Try a valid location QR.")
            cap.release()
            cv2.destroyAllWindows()
            return None

        cv2.imshow("QR Scanner", frame)

        if cv2.waitKey(1) == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    return None