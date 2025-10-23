import customtkinter as ctk
import speech_recognition as sr
import pyttsx3
import youtube_search
import webbrowser

#initialiser la reconnaissance vocale
recognizer = sr.Recognizer()
engine = pyttsx3.init()


#fonctions pour parler
def speak(text):
    engine.say(text)
    engine.runAndWait()

#fonction pour reconnaître la voix
def recognize_speech():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)
        print("je suis à l'écoute parlez maintenant")

        try:
            audio = recognizer.listen(source)
            command = recognizer.recognize_google(audio, language="fr-FR")
            print(f"Vous avez dit: {command}")
            return command.lower()
        except sr.UnknownValueError:
            speak("Je n'ai pas compris, pouvez-vous répéter?")
            return ""
        except sr.RequestError:
            speak("Erreur de connexion")
            return ""

#fonction pour executer les commandes
def execute_command(command, app=None):
    if "ouvre youtube" in command:
        speak("Ouverture de YouTube")
        webbrowser.open("https://www.youtube.com")
    elif "joue" in command:
        song_name = command.replace("joue", "").strip()
        speak(f"Recherche de {song_name} sur YouTube")

        #recherche sur yt
        results = youtube_search.YoutubeSearch(song_name, max_results=1).to_dict()
        if results:
            video_url = f"https://www.youtube.com/watch?v={results[0]['id']}" 
            speak(f"Lecture de {results[0]['title']}.")
            webbrowser.open(video_url)
        else:
            speak("Désolé, je n'ai pas trouvé la chanson.")
    elif "ouvre chatgpt" in command:
        speak("Ouverture de ChatGPT")
        webbrowser.open("https://chat.openai.com")
    elif "quelle heure est-il" in command:
        from datetime import datetime
        now = datetime.now()
        current_time = now.strftime("%H:%M")
        speak(f"Il est {current_time}")
    elif "ouvre google" in command:
        speak("Ouverture de Google")
        webbrowser.open("https://www.google.com")
    elif "ouvre gmail" in command:
        speak("Ouverture de Gmail")
        webbrowser.open("https://mail.google.com")
    elif "quitter" in command or "exit" in command:
        speak("Au revoir!")
        if app is not None:
            app.quit()
    else:
        speak("Commande non reconnue, veuillez réessayer.")

#Initialisation de l'app

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


app = ctk.CTk()
app.title("Assistant Vocal")    
app.geometry("500x400")

#cration d'un label pour saluer l'utilisateur

label = ctk.CTkLabel(app, text="Bienvenue dans l'Assistant Vocal", font=("Helvetica", 16))
label.pack(pady=30)

#création des boutons pour les différentes fonctionnalités

def on_ecouter():
    command = recognize_speech()
    execute_command(command, app)

ecouter_btn = ctk.CTkButton(app, text="Écouter", command=on_ecouter, font=("Helvetica", 14), height=50, width=200, fg_color="green", hover_color="lightgreen")
ecouter_btn.pack(pady=20)

quitter_btn = ctk.CTkButton(app, text="Quitter", command=app.quit() ,font=("Helvetica", 14), height=50, width=200, fg_color="red")
quitter_btn.pack(pady=20)

app.mainloop()
#lancer l'app