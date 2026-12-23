import pytest

from examples.snake.snake import Snake


class FakeInputManager:
    def __init__(self, pressed_actions):
        self.pressed_actions = set(pressed_actions)

    def is_down(self, action):
        return action in self.pressed_actions

    def consume_pending_touch_actions(self, action):
        return False


@pytest.mark.parametrize(
    ("direction", "opposite_action"),
    [
        (Snake.LEFT, Snake.RIGHT),
        (Snake.RIGHT, Snake.LEFT),
        (Snake.UP, Snake.DOWN),
        (Snake.DOWN, Snake.UP),
    ],
)
def test_snake_cannot_reverse_direction(direction, opposite_action):
    snake = Snake(100, 100, FakeInputManager({opposite_action}))
    snake.direction = direction

    snake.handle_input()
    assert snake.direction == direction
