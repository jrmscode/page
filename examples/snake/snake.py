import pygame

from examples.snake.food import Food
from page.colors import Colors
from page.entity import Entity


class Snake(Entity):
    """Represents the snake in the game."""

    LEFT = "LEFT"
    RIGHT = "RIGHT"
    UP = "UP"
    DOWN = "DOWN"

    def __init__(self, x, y, input_manager, sfx=None):

        super().__init__(
            x,
            y,
            color=Colors.CYBER_CYAN,
        )

        self.sfx = sfx
        self.move_count = 0
        self.eat_animation_timer = 0.0

        self.cell_size = 32
        self.direction = None
        self.length = 1
        self.positions = [(x, y)]
        self.is_dead = False
        self.input_manager = input_manager

        self.move_timer = 0.0
        self.move_interval = 0.25

    def draw(self, screen, camera):
        segments = self.positions[-self.length :]

        for x, y in segments[:-1]:
            pygame.draw.rect(
                screen,
                self.color,
                (x - camera.x, y - camera.y, self.width, self.height),
                border_radius=4,
            )

        self.draw_head(screen, camera)

    def draw_head(self, screen, camera):
        head_x, head_y = self.positions[-1]

        rect = pygame.Rect(
            head_x - camera.x,
            head_y - camera.y,
            self.width,
            self.height,
        )

        color = Colors.CYBER_RED_CARMESI if self.is_dead else self.color

        pygame.draw.rect(
            screen,
            color,
            rect,
            border_radius=5,
        )

        if self.eat_animation_timer > 0:
            pygame.draw.rect(
                screen,
                Colors.CYBER_PINK,
                rect,
                2,
                border_radius=5,
            )

        eye_color = (255, 255, 255)

        if self.direction == self.RIGHT:
            eyes = [
                (rect.right - 8, rect.top + 8),
                (rect.right - 8, rect.bottom - 8),
            ]

        elif self.direction == self.LEFT:
            eyes = [
                (rect.left + 8, rect.top + 8),
                (rect.left + 8, rect.bottom - 8),
            ]

        elif self.direction == self.UP:
            eyes = [
                (rect.left + 8, rect.top + 8),
                (rect.right - 8, rect.top + 8),
            ]

        elif self.direction == self.DOWN:
            eyes = [
                (rect.left + 8, rect.bottom - 8),
                (rect.right - 8, rect.bottom - 8),
            ]
        else:
            eyes = []

        for eye in eyes:
            pygame.draw.circle(
                screen,
                eye_color,
                eye,
                3,
            )

    def handle_input(self):

        if (
            self.input_manager.is_down("LEFT")
            or self.input_manager.consume_pending_touch_actions("LEFT")
        ) and self.direction != self.RIGHT:
            self.direction = self.LEFT

        elif (
            self.input_manager.is_down("RIGHT")
            or self.input_manager.consume_pending_touch_actions("RIGHT")
        ) and self.direction != self.LEFT:
            self.direction = self.RIGHT

        elif (
            self.input_manager.is_down("UP")
            or self.input_manager.consume_pending_touch_actions("UP")
        ) and self.direction != self.DOWN:
            self.direction = self.UP

        elif (
            self.input_manager.is_down("DOWN")
            or self.input_manager.consume_pending_touch_actions("DOWN")
        ) and self.direction != self.UP:
            self.direction = self.DOWN

    def move(self):
        if self.direction == self.LEFT:
            self.x -= self.cell_size
            # print(f"Snake moved left to {self.x}, {self.y}")

        elif self.direction == self.RIGHT:
            self.x += self.cell_size
            # print(f"Snake moved right to {self.x}, {self.y}")

        elif self.direction == self.UP:
            self.y -= self.cell_size
            # print(f"Snake moved up to {self.x}, {self.y}")

        elif self.direction == self.DOWN:
            self.y += self.cell_size
            # print(f"Snake moved down to {self.x}, {self.y}")

        self.positions.append((self.x, self.y))
        self.positions = self.positions[
            -self.length :
        ]  # Keep only the last 'length' positions

    def update(self, dt):
        self.handle_input()

        self.eat_animation_timer = max(0.0, self.eat_animation_timer - dt)

        if self.direction is None or self.is_dead:
            return

        self.move_timer += dt
        if self.move_timer >= self.move_interval:
            self.move_timer -= self.move_interval
            self.move()

            self.move_count += 1

            if self.sfx is not None and self.move_count % 2 == 0:
                self.sfx.play_move()

    def on_collision(self, other):
        # change snake when it collides with food
        if isinstance(other, Food):
            self.length += 1
            self.eat_animation_timer = 0.2
            print("Snake updated length to", self.length)
