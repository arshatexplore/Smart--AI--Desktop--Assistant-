import speech_recognition as sr
import webbrowser
import datetime
import os
import wikipedia
import pywhatkit



from gtts import gTTS          # Google Text-to-Speech
from playsound import playsound  # Audio play karne ke liye

# --- NAYA AUR BULLETPROOF SPEAK FUNCTION ---
def speak(text):
    print(f"Assistant: {text}")
    # 1. Google se bola ki is text ko audio me badlo (Hindi + English mix)
    tts = gTTS(text=text, lang='hi', slow=False)
    
    # 2. Ek temporary audio file save ki
    filename = "temp_voice.mp3"
    tts.save(filename)
    
    # 3. Us audio file ko play kiya
    playsound(filename)
    
    # 4. Play hone ke baad file ko delete kar diya taaki kachra na jama ho
    os.remove(filename)

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\nSunoongaa... (Listening...)")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Pehchaan raha hoon... (Recognizing...)")
        query = r.recognize_google(audio, language='en-in')
        print(f"Tumne kaha: {query}")
        
    except Exception as e:
        print("Dobara bolo please...")
        return "None"
        
    return query

if __name__ == "__main__":
    speak("Hello Arsh bhai, main bilkul taiyaar hoon. Bolo kya kaam hai?")
    
    while True:
        query = takeCommand().lower()

        if 'open youtube' in query:
            speak("Opening Youtube, Arsh bhai")
            webbrowser.open("youtube.com")

        elif 'open google' in query:
            speak("Opening Google")
            webbrowser.open("google.com")

        # Ab ye time pakka bolega!
        elif 'time' in query or 'clock' in query:
            now = datetime.datetime.now()
            hour = now.strftime("%I")    
            minute = now.strftime("%M")  
            am_pm = now.strftime("%p")   
            
            time_text = f"Arsh bhai, abhi time hua hai {hour} bajkar {minute} minute {am_pm}"
            speak(time_text)

        elif 'wikipedia' in query:
            speak("Wikipedia par check kar raha hoon...")
            # Query me se 'wikipedia' word ko hata rahe hain taaki sirf topic bache
            query = query.replace("wikipedia", "")
            try:
                # Wikipedia se sirf shuruat ki 2 lines (sentences) nikalenge
                results = wikipedia.summary(query, sentences=2)
                speak("Arsh bhai, wikipedia ke mutaabik...")
                print(results)
                speak(results)
            except Exception as e:
                speak("Sorry bhai, mujhe iske baare me wikipedia par kuch nahi mila.")

        # Superpower 2: Google Par Direct Search
        elif 'search' in query and 'on google' in query:
            # Jaise tumne bola: "search machine learning on google"
            # Hum 'search' aur 'on google' ko hata kar sirf topic nikalenge
            search_query = query.replace("search", "").replace("on google", "").strip()
            speak(f"Google par {search_query} search kar raha hoon")
            webbrowser.open(f"https://www.google.com/search?q={search_query}")

        
        elif 'play' in query:
            # Agar tumne bola "play brown munde on youtube" ya "play bairan song"
            # Hum 'play' aur 'on youtube' ko hata denge taaki sirf gaane ka naam bache
            song = query.replace("play", "").replace("on youtube", "").strip()
            
            speak(f"YouTube par {song} ko direct play kar rahi hoon, Arsh bhai")
            
            # Yeh line automatically browser kholegi, gaana search karegi aur PEHLA video play kar degi!
            pywhatkit.playonyt(song)

        elif 'bye' in query or 'stop' in query:
            speak("Achha bhai, bye bye!")
            break