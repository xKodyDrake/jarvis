""" 
    Name: jarvis.py 
    Author: Kody Drake
    Created: 02/21/2026
    Purpose: Render voice into text, text into speech, and control function with voice commands
             Seach Wikipedia with voice commands and return a summary of the topic
""" 
# Have to install PyAudio, but don't have to import it in the code
# SpeechRecognition library uses PyAudio directly to access the microphone
# pip install pyaudio
# pip install setuptools
# pip install SpeechRecognition
import speech_recognition as sr
from sys import exit
from time import sleep
from text_to_speech_cli_4 import TextToSpeech
from wikipedia_oop import WikipediaApp

class Jarvis:

    def __init__(self) -> None:

        # Create SpeechRecognition recognizer object
        self.r = sr.Recognizer()

        # Create TextToSpeech object
        self.text_to_speech = TextToSpeech()

        # Greet the user and show menu
        self.greet_user()
        self.show_menu()

# ---------------------------------------- USER INPUT ---------------------------------------- #
    def user_input(self):
        """
        Recognize user voice input using
        Speech Recognition module, converts it to text
        """

        # local microphone as source
        with sr.Microphone(device_index=1) as source:

            print("\nListening....")

            # Start listening for speech
            audio = self.r.listen(source)

            try:
                print('Recognizing...')

                # Capture the recognized word in a string variable
                recognized_words = self.r.recognize_google(
                    audio,
                    language="en-US",
                    show_all=True
                )

                # Google Speech Recognition returns a list of dictionaries
                # Pull only the transcript with the highest confidence
                self.query = recognized_words['alternative'][0]['transcript']
                print(self.query)
                # Say quit to exit program

            except sr.UnknownValueError:
                print("Google Speech Recognition could not understand audio")

            except sr.RequestError as e:
                # If there was an error communicating with Google Speech
                print(f"Google Speech did not respond: {e}")

    def greet_user(self):

        # Greet user with opening statement
        greeting = "Hello, I am JARVIS. Accessing menu for you now."
        print(greeting)
        # self.text_to_speech.speak(greeting)

# ---------------------------------------- VOICE COMMANDS ---------------------------------------- #
    def voice_commands(self):

        # Say quit to exit program
        if "quit" in self.query or "goodbye" in self.query or "exit" in self.query:
            response = f"You said '{self.query}'. Goodbye!"
            print(response)
            self.text_to_speech.speak(response)
            exit()

        # Wikipedia search command
        elif "Wikipedia" in self.query or "search" in self.query:
            print("\n+------------------------------+")
            print("|       Search Wikipedia       |")
            print("+------------------------------+")
            print(f"You said '{self.query}'. Accessing Wikipedia now.")

            while True:
                print("\nWhat would you like to search Wikipedia for?")
                # self.text_to_speech.speak(response)
                self.user_input()
                answer = wikipedia_app.get_wikipedia(self.query)
                print(answer)
                self.text_to_speech.speak(answer)
                print("\nDo you want to search again?")
                self.user_input()

                if "no" in self.query or "quit" in self.query or "goodbye" in self.query or "exit" in self.query:
                    response = f"You said '{self.query}'. Returning to main menu now."
                    print(response)
                    self.show_menu()
                    break

                elif "yes" in self.query or "search" in self.query or "Wikipedia" in self.query:
                    response = f"You said '{self.query}'. Searching Wikipedia again now."
                    print(response)
                    continue

    def show_menu(self):
            print("+------------------------------+")
            print("|       JARVIS Main Menu       |")
            print("+------------------------------+")
            print("Commands: Wikipedia, search, quit, exit, goodbye")

# ---------------------------------------- JARVIS ---------------------------------------- #
# Create Jarvis object
jarvis = Jarvis()

# Create WikipediaApp object
wikipedia_app = WikipediaApp()

while True:
    jarvis.user_input()
    jarvis.voice_commands()