from deep_translator import GoogleTranslator

print("===== Language Translation Tool =====")

language_codes = {
    "english": "en",
    "telugu": "te",
    "hindi": "hi",
    "french": "fr",
    "spanish": "es",
    "german": "de"
}

while True:
    text = input("\nEnter text to translate (or type 'quit' to exit): ")

    if text.lower() == "quit":
        print("Program Closed")
        break

    print("\nAvailable Languages:")
    for lang in language_codes:
        print("-", lang)

    source_lang = input("\nEnter source language: ").lower()
    target_lang = input("Enter target language: ").lower()

    if source_lang not in language_codes or target_lang not in language_codes:
        print("Invalid language selected!")
        continue

    try:
        translated_text = GoogleTranslator(
            source=language_codes[source_lang],
            target=language_codes[target_lang]
        ).translate(text)

        print("\nTranslated Text:")
        print(translated_text)

    except Exception as e:
        print("Error:", e)