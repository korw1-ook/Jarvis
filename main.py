import speech_recognition as sr
import webbrowser
import pyttsx3
from musicLibrary import music
import os
from openai import OpenAI

recognizer = sr.Recognizer()
# engine = pyttsx3.init()
# newsapi = "dba856d9d7e74905a1d3ff4579dedd68"

def speak(text):
    try:
        engine = pyttsx3.init()
        engine.say(str(text))
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        print("TTS error:", e)


def processCommand(c):
    if "open google" in c.lower():
        speak("opening google")
        webbrowser.open("https://google.com")
    elif "open youtube" in c.lower():
        speak("opening youtube")
        webbrowser.open("https://www.youtube.com/")
    elif c.lower().startswith("play"):
        link = c.lower().split(" ")[1]
        if link in music:
             webbrowser.open(music[link])
    elif "shut down"in c.lower() or "power off" in c.lower():
        speak("shutting down the laptop")
        os.system("shutdown /s /t 3")    
    elif "restart" in c.lower() or "reboot" in c.lower():
        speak("Restarting")
        os.system("shutdown /r /t 0")
    elif "whatsapp" in c.lower():
        speak("opening whatsapp")
        os.system(r'start shell:AppsFolder\5319275A.WhatsAppDesktop_cv1g1gvanyjgm!App')
    else:
        output = aiprocess(c)
        speak(output)
        
def aiprocess(command):
    from openai import OpenAI

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key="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",
        default_headers={
            "HTTP-Referer": "http://localhost",
            "X-Title": "My Jarvis"
        }
    )

    response = client.chat.completions.create(
        model="openai/gpt-4o",
        messages=[
            {"role": "user", "content": command}
        ],
        max_tokens=500
    )

    return response.choices[0].message.content
    

        
        

if __name__ == "__main__":
    speak("Initializing Jarvis....")
    while True:
        
       
        r = sr.Recognizer()
        
        print("recognizing....")
        try:
            with sr.Microphone() as source:
                print("Listening....")
                audio = r.listen(source, timeout=2,phrase_time_limit=1)
            word = r.recognize_google(audio)
            print("you said: ",word)
                
            if(word.lower() == "jarvis"):
                speak("yes sir")
                with sr.Microphone() as source:
                    print("Jarvis Active....")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    
                    processCommand(command)
            
        except Exception as e:
            print(" error; {0}".format(e))

