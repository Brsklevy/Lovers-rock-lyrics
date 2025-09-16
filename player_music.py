import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "1"
import warnings
warnings.filterwarnings("ignore", category=UserWarning)

import time
import pygame  # type: ignore
from rich.console import Console

console = Console()

pygame.mixer.init()
pygame.mixer.music.load(r"C:\Users\paulo\Downloads\musica\Lovers_Rock.mp3")

def digitar_letra_musica(texto, estilo="white", atraso=0.05):
    for letra in texto:
        console.print(f"[{estilo}]{letra}", end="", soft_wrap=True)
        time.sleep(atraso)
    console.print() 

letra_timing = [
    (0.0, "white", "she might want a kiss"),
    (2.0, "white", "before end of this song"),
    (4.0, "white", "Because love"),
    (7.0, "bold red", "can buuuuuuuuuuuuuurn like a cigarette"),
    (13.0, "bold white", "And leave you with nothing"),
    (17.0, "bold white", "And leave you with nothing"),
    (20.0, "bold blue", "Now, how many mens have you kissed?"),
    (21.0, "bold magenta", "Very few"),
    (22.0, "bold blue", "But you offered me a >>>KISS<<<, Why?"),
    (27.0, "bold magenta", "Such a foolish reason, I'm afraid"),
    (30.0, "bold magenta", "I just.."),
    (31.0, "bold magenta", "Wanted to kiss you")
]

pygame.mixer.music.play(start=133)

inicio_trecho = time.time()

for tempo, estilo, linha in letra_timing:
    while time.time() - inicio_trecho < tempo:
        time.sleep(0.01)
    digitar_letra_musica(linha, estilo=estilo, atraso=0.07)

while pygame.mixer.music.get_busy():
    time.sleep(0.1)
