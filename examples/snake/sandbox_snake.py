from page.engine import Engine

from .snake_scene import SnakeScene

engine = Engine()
engine.scene = SnakeScene()
engine.start()
