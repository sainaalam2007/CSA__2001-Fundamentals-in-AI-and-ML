 ## NavGuide AI+
Smart Indoor Navigation System with Voice Assistance and Crowd Prediction
## Overview
NavGuide AI+ is an intelligent indoor navigation system designed to help users locate rooms and navigate within a building efficiently. The system uses QR-based location detection, machine learning-based crowd prediction, and voice guidance to provide an enhanced navigation experience.
## Features
 QR Code-based location detection
 Indoor navigation using shortest path algorithm
 ML-based crowd prediction to avoid congested areas
 Voice-guided navigation instructions
 Dynamic route adjustment based on crowd density
 Tech Stack
Python
OpenCV (QR scanning)
NetworkX (graph-based navigation)
Scikit-learn (machine learning)
pyttsx3 (voice navigation)
Pandas (data handling)
## How It Works
User scans QR code to detect current location
User enters destination
System predicts crowd levels using ML
Navigation graph updates weights based on crowd
Shortest path is calculated
Voice assistant guides user step-by-step
## How to Run
Bash
pip install networkx scikit-learn pandas pyttsx3 opencv-python
python app.py
## Project Structure

navguide-ai/
│── app.py
│── navigator.py
│── crowd_model.py
│── qr_scanner.py
│── voice.py
│── map_data.py
## Future Improvements
Mobile app integration
Real-time crowd data using sensors
Map visualization with live tracking
Voice command input
## Conclusion
This project is a prototype demonstrating the integration of navigation algorithms, machine learning, and voice assistance for indoor environments.
