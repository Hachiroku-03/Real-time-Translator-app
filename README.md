# Real-Time Translator App

A simple desktop translator application built with Python and Tkinter. It supports translating text and spoken audio into Spanish, Japanese, or Korean, and can also generate spoken output using Google Text-to-Speech.

## Features

- Text translation using Google Translate
- Voice input with microphone recording
- Speech recognition from recorded audio
- Text-to-speech output saving as an MP3 file
- Multi-language support:
  - Spanish
  - Japanese
  - Korean
- User-friendly GUI built with Tkinter

## Project Files

- `translator.py` - Main application logic and GUI
- `ui_practice.py` - Practice/test version of the UI and language selection flow

## Requirements

Make sure Python 3 is installed, then install the required packages:

```bash
pip install deep-translator sounddevice SpeechRecognition scipy gTTS
```

If microphone support is not available on your system, you may also need:

```bash
pip install PyAudio
```

> On Windows, audio input may require a working microphone driver and PortAudio support.

## Running the App

From the project folder, run:

```bash
python translator.py
```

## How to Use

1. Choose the translation mode:
   - Text
   - Voice
2. Select the target language:
   - Spanish
   - Japanese
   - Korean
3. For text translation:
   - Enter text in the input box
   - Click the translation button
4. For voice translation:
   - Click the voice option
   - Speak clearly into the microphone
   - The app records audio for a short duration, recognizes it, translates it, and optionally saves a spoken MP3 file

## Output Files

The app generates audio files such as:

- `Spokenspanish_output.mp3`
- `Spokenjapanese_output.mp3`
- `Spokenkorean_output.mp3`

It also saves the recorded voice as:

- `trans_voice.wav`

## Notes

- This app uses Google Translate and Google Speech Recognition services, so an internet connection is required.
- Audio quality depends on microphone input and environmental noise.
- The project is intended for learning and personal use, and may need improvements for production-level reliability.

## License

This project is provided for educational purposes. Add your preferred license here if you plan to share or distribute it publicly.
