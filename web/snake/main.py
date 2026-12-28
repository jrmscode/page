import pygame

from examples.audio.sfx import CyberpunkSFX
from examples.snake.snake_scene import SnakeScene
from page.engine import Engine

pygame.mixer.pre_init(frequency=44100, size=-16, channels=1, buffer=512)


async def main():
    engine = Engine(width=800, height=800, title="Snake Game")
    sfx = CyberpunkSFX()
    engine.sfx = sfx
    engine.load_scene(SnakeScene(engine.input, sfx))
    await engine.start()
