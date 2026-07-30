import asyncio
import edge_tts
from playsound import playsound
import os
import tempfile



VOICE = "en-US-JennyNeural"

async def create_voice(text, filename):
    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(filename)

def speak(text):
        temp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
        filename = temp.name
        temp.close()
        asyncio.run(create_voice(text, filename))
        playsound (filename)
        os.remove(filename)