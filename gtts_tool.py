#!/usr/bin/env python3

import argparse
import os
import sys
import tempfile
from gtts import gTTS, lang

# --- Language Data ---
# A dictionary of all supported languages by gTTS, for user-friendly display.
# We fetch this directly from the library to stay up-to-date.
try:
    SUPPORTED_LANGUAGES = lang.tts_langs()
except Exception as e:
    print(f"Could not fetch languages from gTTS. Using a fallback list. Error: {e}")
    # Fallback list in case the gTTS server is unreachable on script startup.
    SUPPORTED_LANGUAGES = {
        'af': 'Afrikaans', 'ar': 'Arabic', 'bg': 'Bulgarian', 'bn': 'Bengali', 'bs': 'Bosnian', 
        'ca': 'Catalan', 'cs': 'Czech', 'da': 'Danish', 'de': 'German', 'el': 'Greek', 
        'en': 'English', 'es': 'Spanish', 'et': 'Estonian', 'fi': 'Finnish', 'fr': 'French', 
        'gu': 'Gujarati', 'hi': 'Hindi', 'hr': 'Croatian', 'hu': 'Hungarian', 'id': 'Indonesian', 
        'is': 'Icelandic', 'it': 'Italian', 'iw': 'Hebrew', 'ja': 'Japanese', 'jw': 'Javanese', 
        'km': 'Khmer', 'kn': 'Kannada', 'ko': 'Korean', 'la': 'Latin', 'lv': 'Latvian', 
        'ml': 'Malayalam', 'mr': 'Marathi', 'ms': 'Malay', 'my': 'Myanmar (Burmese)', 
        'ne': 'Nepali', 'nl': 'Dutch', 'no': 'Norwegian', 'pl': 'Polish', 'pt': 'Portuguese', 
        'ro': 'Romanian', 'ru': 'Russian', 'si': 'Sinhala', 'sk': 'Slovak', 'sq': 'Albanian', 
        'sr': 'Serbian', 'su': 'Sundanese', 'sv': 'Swedish', 'sw': 'Swahili', 'ta': 'Tamil', 
        'te': 'Telugu', 'th': 'Thai', 'tl': 'Filipino', 'tr': 'Turkish', 'uk': 'Ukrainian', 
        'ur': 'Urdu', 'vi': 'Vietnamese', 'zh-cn': 'Chinese (Mandarin/China)', 
        'zh-tw': 'Chinese (Mandarin/Taiwan)'
    }

# --- Core Function ---

def generate_speech(text: str, language_code: str, output_filepath: str):
    """
    Generates speech from text using gTTS and saves it to a file.

    Args:
        text (str): The text to be converted to speech.
        language_code (str): The language code (e.g., 'en', 'fr').
        output_filepath (str): The path to save the output MP3 file.
    
    Returns:
        bool: True if successful, False otherwise.
    """
    if not text:
        print("Error: Text cannot be empty.")
        return False
        
    if language_code not in SUPPORTED_LANGUAGES:
        print(f"Error: Language code '{language_code}' is not supported.")
        print("Use --list-languages to see all available language codes.")
        return False

    try:
        print(f"Generating speech in '{SUPPORTED_LANGUAGES[language_code]}' ({language_code})...")
        tts = gTTS(text=text, lang=language_code, slow=False)
        tts.save(output_filepath)
        print(f"Speech successfully saved to '{output_filepath}'")
        return True
    except Exception as e:
        print(f"An error occurred during speech generation: {e}")
        return False

# --- CLI Functions ---

def handle_cli_args():
    """Parses and handles command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Generate speech from text using gTTS via CLI or a Web App.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    
    parser.add_argument(
        "text",
        nargs="?", # Makes the argument optional
        default=None,
        help="The text to convert to speech. Required unless using --app or --list-languages."
    )
    
    parser.add_argument(
        "-l", "--language",
        default="en",
        help="The language code for the speech (e.g., 'en', 'es', 'fr').\nDefault is 'en'."
    )
    
    parser.add_argument(
        "-o", "--output",
        default="output.mp3",
        help="The filename for the output audio file.\nDefault is 'output.mp3'."
    )

    parser.add_argument(
        "--list-languages",
        action="store_true",
        help="Display a list of all supported languages and their codes."
    )

    parser.add_argument(
        "--app",
        action="store_true",
        help="Launch the Gradio web application interface."
    )

    args = parser.parse_args()

    if args.app:
        print("Launching Gradio web application...")
        launch_gradio_app()
    elif args.list_languages:
        print_languages()
    elif args.text:
        generate_speech(args.text, args.language, args.output)
    else:
        # If no text is provided and no other flags are set, show help.
        parser.print_help()
        sys.exit(1)

def print_languages():
    """Prints a formatted list of available languages."""
    print("="*40)
    print("Available Languages (Code: Name)")
    print("="*40)
    for code, name in sorted(SUPPORTED_LANGUAGES.items()):
        print(f"{code:<10} : {name}")
    print("="*40)


# --- Gradio App Functions ---

def launch_gradio_app():
    """Initializes and launches the Gradio web interface."""
    try:
        import gradio as gr
    except ImportError:
        print("Gradio is not installed. Please run 'pip install gradio' to use the web app.")
        sys.exit(1)

    def text_to_speech_gradio(text: str, language_name: str):
        """
        Gradio-compatible function to handle text-to-speech conversion.
        
        Args:
            text (str): Text from the Gradio input box.
            language_name (str): The full language name from the dropdown.
        
        Returns:
            str: The filepath of the generated audio to be played in Gradio's audio component.
        """
        if not text:
            raise gr.Error("Please enter some text to generate speech.")

        # Create a reverse mapping from name to code for easy lookup
        lang_name_to_code = {v: k for k, v in SUPPORTED_LANGUAGES.items()}
        language_code = lang_name_to_code.get(language_name)

        if not language_code:
            raise gr.Error(f"Invalid language '{language_name}' selected.")

        # Use a temporary file to store the output
        # Gradio will automatically handle serving this file
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tmpfile:
            output_filepath = tmpfile.name
        
        success = generate_speech(text, language_code, output_filepath)

        if success:
            return output_filepath
        else:
            # Clean up the temp file if generation failed
            if os.path.exists(output_filepath):
                os.remove(output_filepath)
            raise gr.Error("Failed to generate audio. Please check the console for errors.")

    # Prepare sorted list of language names for the dropdown
    language_choices = sorted(SUPPORTED_LANGUAGES.values())

    # Define the Gradio Interface
    iface = gr.Interface(
        fn=text_to_speech_gradio,
        inputs=[
            gr.Textbox(lines=5, label="Text to Speak", placeholder="Enter your text here..."),
            gr.Dropdown(choices=language_choices, label="Language", value="English")
        ],
        outputs=gr.Audio(label="Generated Speech", type="filepath"),
        title="gTTS Factory",
        description="A simple interface to convert text to speech. Enter text, select a language, and click submit.",
        allow_flagging="never",
        examples=[
            ["Hello, Gradio is a great tool for building machine learning apps.", "English"],
            ["你好嗎？ 這是谷歌文字转语音。", "Chinese (Mandarin/Taiwan)"],
            ["La vida es bella.", "Spanish"]
        ]
    )

    # Launch the app
    iface.launch(share=True)


# --- Main Execution ---

if __name__ == "__main__":
    handle_cli_args()
