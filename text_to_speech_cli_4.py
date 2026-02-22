""" 
    Name: text_to_speech_cli_4.py 
    Author: Kody Drake
    Created: 02/06/2026
    Purpose: Render text into speech 
    This library has many modules with which you can try 
    changing the voice, volume, and speed rate of the audio. 
    https://pypi.org/project/pyttsx3/ 
    https://pyttsx3.readthedocs.io/en/latest/ 
""" 
# pip install pyttsx3 
import pyttsx3
 
class TextToSpeech(): 
    def __init__(self):
        # -------------- INITIALIZE TEXT TO SPEECH ENGINE ------------ # 
        # init function creates an engine instance/object for speech synthesis 
        # initialize self.engine 
        self.engine = pyttsx3.init()

        # --------------- VOICE PROPERTIES CONSTANTS ----------------- # 
        # The constants stay the same 
 
        self.RATE = 200          # int default: 200 words per minute
        self.VOLUME = .7         # float default: 1.0, range: 0.0 to 1.0 inclusive
        self.VOICE = 0           # int default: 0 for David (male), 1 for Zira (female)
 
        # ------------------ SET VOICE PROPERTIES -------------------- # 
        # Set properties before you add items to say 
        # Use self.engine to set voice properties 
        self.engine.setProperty("rate", self.RATE)        # Speed for words per minute
        self.engine.setProperty("volume", self.VOLUME)    # Volume 0.0 to 1.0

        # Retrieves all available voices on the system in a list
        # Index the list to set the voice property
        voices = self.engine.getProperty("voices")

        # You can print the voices list to see available voices on your system
        # for voice in voices:
            # print(voice)

        # Set the voice property
        self.engine.setProperty("voice", voices[self.VOICE].id)
 
    def speak(self, speak):
        # Ignore empty input as .strip() removes whitespace
        text = speak.strip()

        # If there isn't any text, say goodbye and quit program
        if not text:
            speak = ("Goodbye!")
            self.speak(speak)
            quit()
        
        # Else, speak the text
        else:
            # self.engine say
            self.engine.say(text)
            
            # Program will not continue execution until all speech conversion has completed
            self.engine.runAndWait()

def main(): 
    # Create text to speech object
    text_to_speech = TextToSpeech() 

    while True:
        # Get input from user 
        speak = input("What would you like me to say?\n> ")
 
        # Queue up things to say 
        text_to_speech.speak(speak)

# Run the main function unless this file is imported 
if __name__ == "__main__": 
    main()