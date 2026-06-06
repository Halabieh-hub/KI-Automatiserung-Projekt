from groq import Groq
from dotenv import load_dotenv
import os
import time
from datetime import datetime

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

PLATFORMS = {
    "1": "Instagram",
    "2": "LinkedIn",
    "3": "Twitter/X",
    "4": "E-Mail Newsletter",
    "5": "Blog-Artikel"
}

TONES = {
    "1": "professionell",
    "2": "freundlich & locker",
    "3": "motivierend",
    "4": "informativ"
}

def generate_content(thema, plattform, ton, zielgruppe):
    prompt = f"""Erstelle professionellen {plattform}-Marketing-Content auf Deutsch.
Thema: {thema}
Zielgruppe: {zielgruppe}
Ton: {ton}
Erstelle vollständigen, sofort verwendbaren Content mit allen nötigen Elementen."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

def save_content(thema, plattform, content):
    os.makedirs("output", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"output/{plattform.replace('/', '_')}_{timestamp}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"Plattform: {plattform}\nThema: {thema}\n\n{content}")
    return filename

def main():
    print("\n" + "="*50)
    print("   KI Marketing-Content Generator")
    print("   Powered by Groq (kostenlos)")
    print("="*50 + "\n")

    thema = input("Thema / Produkt: ").strip()
    zielgruppe = input("Zielgruppe: ").strip() or "Allgemein"

    print("\nPlattform wählen:")
    for key, val in PLATFORMS.items():
        print(f"  {key}. {val}")
    plattform = PLATFORMS.get(input("Nummer: ").strip(), "Instagram")

    print("\nTon wählen:")
    for key, val in TONES.items():
        print(f"  {key}. {val}")
    ton = TONES.get(input("Nummer: ").strip(), "professionell")

    print(f"\nGeneriere {plattform}-Content... bitte warten!\n")
    content = generate_content(thema, plattform, ton, zielgruppe)

    print("="*50)
    print(content)

    if input("\nSpeichern? (j/n): ").strip().lower() == "j":
        filename = save_content(thema, plattform, content)
        print(f"Gespeichert: {filename}")

if __name__ == "__main__":
    main()