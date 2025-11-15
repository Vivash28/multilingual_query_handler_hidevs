from googletrans import Translator

def translate_to_english(text: str) -> str:
    translator = Translator()
    try:
        translation = translator.translate(text, dest='en')
        return translation.text
    except Exception as e:
        return f"Translation error: {str(e)}"

def main():
    print("Multilingual Support - Translate to English")
    while True:
        user_input = input("Enter your query (or type 'exit' to quit):\n")
        if user_input.lower() == 'exit':
            print("Exiting...")
            break
        translated_text = translate_to_english(user_input)
        print(f"Translated: {translated_text}\n")

if __name__ == "__main__":
    main()
