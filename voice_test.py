import asyncio
import edge_tts
import pygame

TEXT = "Hello Boss. I am EIDTRM. Nice to finally meet you."

VOICE = "en-US-JennyNeural"

OUTPUT = "voice.mp3"


async def create_voice():
    communicate = edge_tts.Communicate(TEXT, VOICE)
    await communicate.save(OUTPUT)


asyncio.run(create_voice())

pygame.init()
pygame.mixer.init()
pygame.mixer.music.load(OUTPUT)
pygame.mixer.music.play()

while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)