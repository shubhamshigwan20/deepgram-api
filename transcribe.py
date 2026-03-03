import os
import asyncio
from deepgram import DeepgramClient
from dotenv import load_dotenv

load_dotenv()

DEEPGRAM_API_KEY = os.getenv("DEEPGRAM_API_KEY")

async def main():
    if not DEEPGRAM_API_KEY:
        raise ValueError("Please set DEEPGRAM_API_KEY in your environment.")

    deepgram = DeepgramClient(api_key=DEEPGRAM_API_KEY)

    AUDIO_URL = "https://files.catbox.moe/451hp7.mp3"

    # ✅ Correct v4+ syntax
    response = await deepgram.transcription.prerecorded(
        {"url": AUDIO_URL},
        {
            "model": "nova-2",
            "smart_format": True,
            "diarize": True
        }
    )

    transcript = response["results"]["channels"][0]["alternatives"][0]["transcript"]

    print("\n=== TRANSCRIPTION ===\n")
    print(transcript)

    with open("output.txt", "w", encoding="utf-8") as f:
        f.write(transcript)

    print("\nSaved to output.txt")


if __name__ == "__main__":
    asyncio.run(main())