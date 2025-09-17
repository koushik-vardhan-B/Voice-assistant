import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import pyjokes
import os
import sys

# Initialize speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 170)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Female voice

def talk(text):
    print("🎙️ Farmer Friend:", text)
    engine.say(text)
    engine.runAndWait() 

# Predefined queries mapping for Kerala crops and agriculture
kerala_agri_queries = {
    "crops in kerala": "Agriculture in Kerala",
    "pests in brinjal": "Brinjal pest management",
    "pests in tomato": "Tomato pest management",
    "pests in paddy": "Rice pest management",
    "soil types in kerala": "Soil types of Kerala",
    "irrigation methods": "Irrigation in India",
    "fertilizers for paddy": "Fertilizer use in rice cultivation",
    "farming techniques": "Farming in Kerala"
}

def get_wiki_summary(query, sentences=3):
    """
    Fetch summary from Wikipedia with fallback to mapped queries
    """
    try:
        # Check if query matches mapping
        mapped_query = kerala_agri_queries.get(query.lower(), query)
        results = wikipedia.search(mapped_query)
        if results:
            page = wikipedia.page(results[0])
            summary = wikipedia.summary(page.title, sentences=sentences)
            return summary
        else:
            return "Sorry, I couldn't find relevant information."
    except wikipedia.DisambiguationError as e:
        return f"Your query is too broad. Did you mean {e.options[0]}?"
    except Exception as e:
        print("Error:", e)
        return "Sorry, I had trouble fetching information."

def take_command():
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎧 Listening...")    
        listener.adjust_for_ambient_noise(source)
        voice = listener.listen(source)
    try:
        command = listener.recognize_google(voice)
        command = command.lower()
        print("🗣️ You said:", command)
    except sr.UnknownValueError:
        talk("Sorry bro, I didn’t catch that.")
        return ""
    except sr.RequestError:
        talk("Network issue with Google service.")
        return ""
    return command

def run_farmer():
    command = take_command()

    if "play" in command:
        song = command.replace("play", "")
        talk("Playing on YouTube 🎶")
        try:
            import pywhatkit
            pywhatkit.playonyt(song)
        except Exception as e:
            talk("Sorry, I couldn't play that on YouTube.")
            print(f"Error: {e}")

    elif "what's the time" in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        talk(f"It’s {time} ⏰")

    elif "who is" in command or "what is"  in command or "tell me about" in command:
        query = command.replace("who is", "").replace("what is", "").replace("tell me about", "").strip()
        if query:
            info = get_wiki_summary(query, sentences=3)
            talk(info)
        else:
            talk("Please specify your question.")

    elif "farming" in command or "farm" in command or "agriculture" in command:
        query = command.replace("farming", "").replace("farm", "").replace("agriculture", "").strip()
        if query:
            info = get_wiki_summary(query + " agriculture", sentences=4)
            talk(info)
        else:
            talk("Please specify your farming question.")
    
    elif "crops" in command and "grow" in command:
        search_query = "crops grown in Kerala"
        info = get_wiki_summary(search_query, sentences=3)
        talk(info)


    elif "pest" in command and "crop" in command:
        words = command.split()
        pest = None
        crop = None
        for i, word in enumerate(words):
            if word == "pest" and i + 1 < len(words):
                pest = words[i + 1]
            if word == "crop" and i + 1 < len(words):
                crop = words[i + 1]
        if pest and crop:
            search_query = f"{pest} pest management in {crop} crop Kerala"
            info = get_wiki_summary(search_query)
            talk(info)
        else:
            talk("Please specify both the pest and the crop for suggestions.")
    elif "fertilizer" in command or "fertiliser" in command:
    # Try to extract crop name from command
        words = command.split()

        crop = None
        for i, word in enumerate(words):
            if word in ["brinjal", "tomato", "paddy", "rice", "coconut", "pepper"]:
                crop = word
                break

        if crop:
            search_query = f"fertilizer for {crop} in Kerala"
            info = get_wiki_summary(search_query)
            talk(info)
        else:
            talk("Please tell me the crop name, like brinjal or paddy, to give fertilizer advice.")

    elif "open chrome" in command:
        chrome_path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
        if os.path.exists(chrome_path):
            talk("Opening Chrome 🚀")
            os.startfile(chrome_path)
        else:
            talk("Chrome path not found 😬")

    elif "open code" in command or "open vs code" in command:
        talk("Opening VS Code 💻")
        os.system("code")

    elif "exit" in command or "stop" in command:
        talk("Okay bro, see you later 👋")
        sys.exit()

    elif command != "":
        talk("I heard you, but I don’t understand that yet 😅")

talk("Yo! I'm Farmer Friend – your personal farming assistant 💡")
while True:
    run_farmer()
