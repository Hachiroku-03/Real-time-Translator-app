from deep_translator import GoogleTranslator
import sounddevice as sd
import speech_recognition as sr
from scipy.io import wavfile
from gtts import gTTS
import tkinter as tk
# from tkinter import tkk, messagebox

root = tk.Tk()
root.title("Real-time translator")
root.geometry("500x500")

def translate():
        sample_rate = 44100
        duration = 5
        file_name = "trans_voice.wav"
        
        mode = selected_translation.get()

        user_language = selected_language.get()

        if user_language == "Spanish":
            target_code = "es"
            lang_name = "spanish"
        elif user_language == "Japanese":
            target_code = "ja"
            lang_name = "japanese"
        elif user_language == "Korean":
            target_code = "ko"
            lang_name = "korean"
        else:
            top_label.config(text="Invalid language selection.\n")
            return

        if mode == "Text":
            sub_mode = selected_text_translation.get()

            if sub_mode == "Text_to_text":
                # if user_entry.lower() == "exit":
                #     sys.exit()
                
                user_input = user_entry.get().strip()

                if user_input == "":
                    top_label.config(text="Insert the text you want to translate")
                    return
                

                translated_text = GoogleTranslator(source="auto", target=target_code).translate(user_input)
                my_label1.config(text=translated_text)

            elif sub_mode == "Text_to_speech":

                top_label.config(text="Proccessing voice translation.......")

                translated_text = GoogleTranslator(source="auto", target=target_code).translate(user_input)

                output_filename = f"Spoken{lang_name.lower()}_output.mp3"

                tts_speech = gTTS(text=translated_text, lang=target_code )
                tts_speech.save(output_filename)
           
          
        elif mode == "Voice":
            top_label.config(text="\nListening..... speak your message now!.")
            audio_data = sd.rec(int(duration*sample_rate), samplerate=sample_rate, channels=1, dtype='int16')
            sd.wait()
            top_label.config(text="Procesing audio.")
            
            wavfile.write(file_name, sample_rate, audio_data)
            
            recognizer = sr.Recognizer()
            with sr.AudioFile(file_name) as source:
               audio_data = recognizer.record(source)
               try:
                    recognized_text = recognizer.recognize_google(audio_data)
                    top_label.config(text="Translator") 
                    my_label2.config(text=f"✅ Recognized:\n{recognized_text}")
                    
               except sr.UnknownValueError:
                    top_label.config(text="Translator")
                    my_label2.config(text="❌ Could not understand audio. Please try again.")
                    return 
                    
               except Exception as e:
                    my_label2.config(text=f" Error: {e}")
                    return

            # CLONE VOCIE 


            voice_choice = selected_voice_translation.get()

            if voice_choice == "Voice_to_speech":
                print("\n[Switchboard] Initiallizing Voice Cloning Engine...")

                translated_text = GoogleTranslator(source="auto", target=target_code).translate(recognized_text)
          
                top_label.config(text="[API] Sending text to text-to-speech engine...")

                output_filename = f"Spoken{lang_name.lower()}_output.mp3"

                tts_speech = gTTS(text=translated_text, lang=target_code )
                tts_speech.save(output_filename)
                
                top_label.config(text=f"✨ Success! Your speech file has been rendered as '{output_filename}'")
                
                # continue
            elif voice_choice == "Voice_to_text":


                 translated_text = GoogleTranslator(source="auto", target=target_code).translate(recognized_text)
                 my_label2.config(text=f"\nFinal Written Translation: {translated_text}\n")

top_label = tk.Label(root,text="Translator", font=("Arial", 16))
top_label.pack()

user_entry = tk.Entry(root, font=("Arial", 13))
user_entry.pack(pady=20)

selected_translation = tk.StringVar()
selected_translation.set("Text")

dropdown_main = tk.OptionMenu(root, selected_translation, "Text","Voice")
dropdown_main.pack(pady=20)

selected_text_translation = tk.StringVar()
selected_text_translation.set("Text_to_text")

dropdown1 = tk.OptionMenu(root, selected_text_translation, "Text_to_text","Text_to_speech")
dropdown1.pack(pady=20)

selected_voice_translation = tk.StringVar()
selected_voice_translation.set("Voice_to_text")

dropdown2 = tk.OptionMenu(root, selected_voice_translation, "Voice_to_text", "Voice_to_speech")
dropdown2.pack(pady=20)

selected_language = tk.StringVar()
selected_language.set("Spanish")

dropdown3 = tk.OptionMenu(root, selected_language, "Spanish", "Japanese", "Korean")
dropdown3.pack(pady=20)

my_label1 = tk.Label(root, text="Translate text...", font=("Arial", 16))
my_label1.pack()

button1 = tk.Button(root, text="Translate text", command=translate)
button1.pack()

my_label2 = tk.Label(root, text="Record voice...", font=("Arial", 16))
my_label2.pack()

button2 = tk.Button(root, text="Translate", command=translate)
button2.pack()

root.mainloop()
