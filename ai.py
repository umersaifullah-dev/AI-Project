import os
import speech_recognition as sr
from voice import speak
import webbrowser
import urllib.parse

recognizer =  sr.Recognizer()




programs = {
    "steam": r"I:\Steam\steam.exe",
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "discord": r"C:\Users\dell\AppData\Local\Discord\app-1.0.9243\Discord.exe",
    "cs16": r"G:\Game\Counter Strike 1.6\GSClient 1.6\hl.exe",
}
websites = {
    "youtube" : "https://www.youtube.com/" ,
    "instagram" : "https://www.instagram.com/" ,
    "chatgpt": "https://chatgpt.com" ,
}


learned_programs = {}
vocabulary= {}

if os.path.exists("vocabulary.txt"):
      with open ("vocabulary.txt", "r")as file:
       for line in file:  
            line = line.strip()

            if "=" in line:
                wrong, correct = line.split("=" , 1)  
                vocabulary[wrong] = correct  
if os.path.exists("learned_programs.txt"):
 with open("learned_programs.txt","r" ) as file:             
    for line in file:    
        line = line.strip()

        if "=" in line:
           name,path = line.split("=", 1)
           learned_programs[name] = path
print(learned_programs)         
    
 
print("Good Morning! I am your Personal AI Assistant.")
speak("Good Morning! I am your Personal AI Assistant.")




# ==========================
# Memory System
# ==========================

if os.path.exists("memory.txt"):
    with open("memory.txt", "r") as file:
        name = file.read()
    print("Welcome back Sir!")
    speak("Welcome Back Sir!")

else:
    print("I don't know you yet.")
    speak("I don't know you yet.")
    name = input("What is your name? ")

    with open("memory.txt", "w") as file:
        file.write(name)

    print("Nice to meet you, " + name + "!")
    speak("Nice to meet you, " + name + "!")


# ==========================
# Voice Function
# ==========================



# ==========================
# Test Microphone
# ==========================
def listen():

 
  
    with sr.Microphone() as source:
        print("Listening, Sir...")

        recognizer.adjust_for_ambient_noise(source, duration=1)

        audio = recognizer.listen(source)

    return recognizer.recognize_google(audio).lower()
 





print("Testing microphone...")

try:
    question = listen()
    print("You said:", question)
except Exception as e:
    print("Microphone Error:", e)
    

# ==========================
# Main Loop
# ==========================

while True:

    question = listen()
    print("You said:", question)

    program = None

    # ==========================
    # Open Programs
    # ==========================

    if "open" in question:

     program = None

    # ==========================
    # Search built-in programs
    # ==========================
    for app in programs:
        if app in question:
            program = app
            break

    # ==========================
    # Search learned programs
    # ==========================
    if program is None:
        for app in learned_programs:
            if app in question:
                program = app
                break

    # ==========================
    # Search websites
    # ==========================
    if program is None:
        for site in websites:
            if site in question:
                program = site
                break

    # ==========================
    # Open what we found
    # ==========================
    if program is not None:

        if program in programs:
            print(f"Opening {program}, Boss.")
            speak(f"Opening {program}, Boss.")
            os.startfile(programs[program])

        elif program in learned_programs:
            print(f"Opening {program}, Boss.")
            speak(f"Opening {program}, Boss.")
            os.startfile(learned_programs[program])

        elif program in websites:
            print(f"Opening {program}, Boss.")
            speak(f"Opening {program}, Boss.")
            webbrowser.open(websites[program])

        continue

    # ==========================
    # Google Search
    # ==========================
      
    if "search" in question:
      search = question.replace("search", "").strip()  
      if search in vocabulary:
         search = vocabulary[search]

      search= urllib.parse.quote_plus(search)

      url = "https://www.google.com/search?q=" + search

      print(f"Searching Google for {question.replace('search ','')}, Boss.")
      speak(f"Searching Google for {question.replace('search ','')}, Boss.")
      webbrowser.open(url)
      continue
                                                                                                             




    # ==========================
    # If nothing was found
    # ==========================
    print(f"Boss, I don't know where {question.replace('open ', '')} is.")
    speak(f"Boss, I don't know where {question.replace('open ', '')} is.")

    path = input("Please type the full path: ")

    program_name = question.replace("open ", "")
    learned_programs[program_name] = path

    with open("learned_programs.txt", "a") as file:
        file.write(f"{program_name}={path}\n")

    print(f"Thank you Boss! I'll remember {program_name} from now on.")
    speak(f"Thank you Boss! I'll remember {program_name} from now on.")

    os.startfile(path)
    continue
    # ==========================
    # Conversation
    # ==========================

    if question == "hello":
        print("Hello Boss, it's nice to see you again.")
        speak("Hello Boss, it's nice to see you again.")

    elif question == "who is asad?":
        print("Asad is your younger brother, Boss.")
        speak("Asad is your younger brother, Boss.")

    elif question == "how are you?":
        print("I am fine, Boss.")
        speak("I am fine, Boss.")

    elif question == "i am happy":
        print("I'm glad you're happy, Boss!")
        speak("I'm glad you're happy, Boss!")

    elif question == "i am sad":
        print("I'm so sorry, Boss. Is there anything I can do?")
        speak("I'm so sorry, Boss. Is there anything I can do?")

    elif question == "i am angry":
        print("Boss, I can tell you're upset. Let's figure this out together.")
        speak("Boss, I can tell you're upset. Let's figure this out together.")

    elif question == "who are you?":
        print("I am a personal AI assistant. I was created by my owner Umer Saifullah on 30th June 2026.")
        speak("I am a personal AI assistant. I was created by my owner Umer Saifullah on 30th June 2026.")

    elif question == "help":
        print("Boss, I can greet you, remember you, tell you who I am, and open programs.")
        speak("Boss, I can greet you, remember you, tell you who I am, and open programs.")

    elif question == "exit":
        print("Goodbye " + name + "!")
        speak("Goodbye " + name + "!")
        break

    else:
        print("I am still learning, Boss.")
        speak("I am still learning, Boss.")