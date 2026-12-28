from examples.snake.snake_scene import SnakeScene
from page.engine import Engine


async def main():
    engine = Engine(width=800, height=800, title="Snake Game")
    engine.load_scene(SnakeScene(engine.input))
    await engine.start()
