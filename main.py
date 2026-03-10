


import speech_recognition as sr
import webbrowser
import pyttsx3
import sounddevice as sd


print("starting jarvis ")
engine=pyttsx3.init()
def speak(text):
    engine.say(text)
    engine.runAndWait()


r = sr.Recognizer()
while True:
        with sr.Microphone()as source:
            print("listening")
            audio = r.listen(source)
           
        try:
            command = r.recognize_google(audio).lower() #we conver speepch into texrt. 
            print("YOU SAID:"
                    ,command)
            if("youtube" in command):
                speak("opening yotube")
                webbrowser.open("https://youtube.com")
            elif("google" in command):
                speak("opening google")
                webbrowser.open("https://google.com")
            elif("github" in command):
               speak("opening github")
               webbrowser.open("https://github.com")
            elif("time" in command):
                import datetime
                now=datetime.datetime.now()
                print("current time:", now)
            elif("stop" in command):
                print("shutting down")
                break    
            
            
        except sr.UnknownValueError:
         print("sorry i didnt understood")
   

       














































































# recognizer = sr.Recognizer()
# engine=pyttsx3.init()

# def speak(text):
#     engine.say(text)
#     engine.runAndWait()
# speak("ye i am listining..")
# #list for the command
# while True:
#      r = sr.Recognizer()                                                                                   
#      with sr.Microphone() as source:                                                                       
#       print("Speak:")                                                                                   
#       audio = r.listen(source)  
#       command=r.recognize_google(audio)
#       print(command)
#      try:
#       print("You said " + command)
#       if("hello" in command):
#         print("hello have a good dau mait" )
#      except sr.UnknownValueError:
#       print("Could not understand audio")
#      except sr.RequestError as e:
#       print("Could not request results; {0}".format(e))