from page.engine import Engine

from .snake_scene import SnakeScene

engine = Engine()
engine.load_scene(SnakeScene(engine.input))
engine.start()
