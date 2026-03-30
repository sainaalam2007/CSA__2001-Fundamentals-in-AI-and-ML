import pyttsx3
import time

class VoiceGuide:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)

    def speak(self, text):
        print("🔊", text)
        self.engine.say(text)
        self.engine.runAndWait()

    def guide(self, path):
        if not path:
            self.speak("No route found")
            return

        message = "Navigation started. "

        for i in range(len(path) - 1):
            current = path[i]
            nxt = path[i + 1]

            instruction = f"Move from {current} to {nxt}. "
            print("➡️", instruction)

            message += instruction

        message += "You have reached your destination."
        self.speak(message)