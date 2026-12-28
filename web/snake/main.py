from examples.snake.snake_scene import SnakeScene
from page.engine import Engine


async def main():
    engine = Engine(width=640, height=640, title="Snake Game")
    engine.load_scene(SnakeScene(engine.input))
    await engine.start()
