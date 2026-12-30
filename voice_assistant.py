
import pyttsx3
import datetime
import webbrowser

# Initialize voice engine
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def wish_user():
    hour = datetime.datetime.now().hour

    if hour < 12:
        speak("Good Morning!")
    elif hour < 17:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")

    speak("Hello! I am your Python Voice Assistant.")
    speak("How can I help you?")

def run_assistant():
    wish_user()

    while True:
        print("\nChoose an option:")
        print("1. Tell me the time")
        print("2. Tell me the date")
        print("3. Open Google")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak("The current time is " + current_time)

        elif choice == "2":
            current_date = datetime.datetime.now().strftime("%d %B %Y")
            speak("Today's date is " + current_date)

        elif choice == "3":
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        elif choice == "4":
            speak("Goodbye! Have a nice day.")
            break

        else:
            speak("Invalid choice. Please try again.")

if __name__ == "__main__":
    run_assistant()
