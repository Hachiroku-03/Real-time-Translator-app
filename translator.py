from deep_translator import GoogleTranslator
import sys
import sounddevice as sd
import speech_recognition as sr
from scipy.io import wavfile
from gtts import gTTS

def translate():

    while True:
        Spanish = "1"
        Japanese = "2"
        Korea = "3"
        text_translation = "1"
        voice_translation = "2"
        sample_rate = 44100
        duration = 5
        file_name = "trans_voice.wav"
        
        user = input("Select translating option:\n1.Text-To-Translate\n2.Voice Translation\n\n")

        if user != text_translation and user != voice_translation:
            print("Enter option 1 or 2")
            continue
        else:
            pass

        if user == text_translation:
            user_input = input("Select:\n1.Text-transilation\n2.Text-voice-tanslate\n\n")

            if user_input == "1":
                user_text = input("Insert text: \n\n")

                if user_text.lower() == "exit":
                    sys.exit()
                
                if user_text == "":
                    print("Insert the text you want to translate")
                    continue 
                
                user_language = input("Select language:\n1,Spanish\n2,Japanese\n3,Korea\n\n")

                if user_language == Spanish:
                    select_language = GoogleTranslator(source="auto", target="es")
                elif user_language == Japanese:
                    select_language = GoogleTranslator(source="auto", target="ja")
                elif user_language == Korea:
                    select_language = GoogleTranslator(source="auto", target="ko")
                else:
                    print("Invalid language selection. Try again.\n")
                    continue
                

                translated_text = select_language.translate(user_text)
                print(translated_text)

            elif user_input == "2":

                user_texts = input("Insert text: \n\n")
                
                input_language = input("Select langauge target\n1.Spanish\n2.Japanese\n3.Korea\n\n")

                if input_language == Spanish:
                    target_code = "es"
                    lang_name = "spanish"
                elif input_language == Japanese:
                    target_code = "ja"
                    lang_name = "japanese"
                elif input_language == Korea:
                    target_code = "ko"
                    lang_name = "korean"
                else:
                    print("Enter the correct language option")
                    continue

                print("Proccessing voice translation.......")

                translated_text = GoogleTranslator(source="auto", target=target_code).translate(user_texts)

                output_filename = f"Spoken{lang_name.lower()}_output.mp3"

                tts_speech = gTTS(text=translated_text, lang=target_code )
                tts_speech.save(output_filename)

                continue
            
          
        elif user == voice_translation:
            print("\nListening..... speak your message now!.")
            audio_data = sd.rec(int(duration*sample_rate), samplerate=sample_rate, channels=1, dtype='int16')
            sd.wait()
            print("Procesing audio.")
            
            wavfile.write(file_name, sample_rate, audio_data)
            
            recognizer = sr.Recognizer()
            with sr.AudioFile(file_name) as source:
                audio_data = recognizer.record(source)
                user_text = recognizer.recognize_google(audio_data) 
            print(user_text)

            # CLONE VOCIE 

            print("Select your Voice Output type:")
            print("1. Normal Text Translation (Standard)")
            print("2. Cloned Voice Translation (Audio Output)")
            voice_choice = input("\nSelect option (1-2): ")

            if voice_choice == "2":
                print("\n[Switchboard] Initiallizing Voice Cloning Engine...")

                user_language = input(
                    "Select target language for your cloned voice:\n1. Spanish\n2. Japanese\n3. Korea\n\n"
                )

                if user_language == Spanish:
                    target_code = "es"
                    lang_name = "spanish"
                elif user_language == Japanese:
                    target_code = "ja"
                    lang_name = "japanese"
                elif user_language == Korea:
                    target_code = "ko"
                    lang_name = "korean"
                else:
                    print("Invalid language selection.\n")
                    continue

                translated_text = GoogleTranslator(source="auto", target=target_code).translate(user_text)
          
                print("[API] Sending text to text-to-speech engine...")

                output_filename = f"Spoken{lang_name.lower()}_output.mp3"

                tts_speech = gTTS(text=translated_text, lang=target_code )
                tts_speech.save(output_filename)
                
                print(f"✨ Success! Your speech file has been rendered as '{output_filename}'")
                
                continue
            else:

                 user_language = input("Select target language for your cloned voice:\n1. Spanish\n2. Japanese\n3. Korea\n\n")

                 if user_language == Spanish:
                    select_language = GoogleTranslator(source="auto", target="es")
                 elif user_language == Japanese:
                     select_language = GoogleTranslator(source="auto", target="ja")
                 elif user_language == Korea:
                     select_language = GoogleTranslator(source="auto", target="ko")
                 else:
                    print("Invalid language selection.\n")
                    continue

                 translated_text = select_language.translate(user_text)
                 print(f"\nFinal Written Translation: {translated_text}\n")
        
     

translate()
