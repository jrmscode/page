import random
from pathlib import Path

import pygame

from page.colors import Colors
from page.scene import Scene
from page.ui.button import Button
from page.ui.text import Text

from .food import Food
from .snake import Snake


class SnakeScene(Scene):
    """Represents the game scene for the snake game."""

    draws_own_background = True

    WORLD_WIDTH = 640
    WORLD_HEIGHT = 640

    def __init__(self, input_manager, sfx=None):
        self._background_cache = None
        self._background_cache_key = None

        texture_path = (
            Path(__file__).resolve().parents[2]
            / "page"
            / "assets"
            / "image_baaad149.jpg"
        )
        self.outside_texture = pygame.image.load(str(texture_path)).convert()

        super().__init__()

        self.sfx = sfx

        self.game_over = False
        self.input_manager = input_manager
        self.snake = Snake(100, 100, input_manager, self.sfx)
        self.entities.append(self.snake)
        self.food = Food(320, 320)
        self.entities.append(self.food)

        self.score_text = Text("SCORE: 0", color=Colors.CYBER_GREEN_MINT)

        self.length_text = Text("LENGTH: 1", color=Colors.CYBER_GREEN_MINT)

        self.game_over_text = Text("GAME OVER", size=36, color=Colors.CYBER_RED_CARMESI)

        self.restart_button = Button(
            "PRESS (R)",
            (0, 0, 220, 52),
            font_size=24,
            background_color=Colors.CYBER_RED_CARMESI,
        )

        self.reset_game()

    def _get_background(self, screen, camera, paused=False):
        size = screen.get_size()
        cache_key = (size, camera.x, camera.y, self.game_over, paused)

        if self._background_cache is None or self._background_cache_key != cache_key:
            background = pygame.Surface(size).convert()
            texture = self.outside_texture

            # Llena la superficie con la textura.
            for y in range(0, size[1], texture.get_height()):
                for x in range(0, size[0], texture.get_width()):
                    background.blit(texture, (x, y))

            # Pinta el tablero encima de la textura.
            board_rect = pygame.Rect(
                -camera.x,
                -camera.y,
                self.WORLD_WIDTH,
                self.WORLD_HEIGHT,
            )

            board_color = self.get_background_color(paused)
            pygame.draw.rect(background, board_color, board_rect)

            self._background_cache = background
            self._background_cache_key = cache_key

        return self._background_cache

    def reset_game(self):
        self.game_over = False
        self.snake = Snake(100, 100, self.input_manager, self.sfx)

        random_x = (
            random.randint(0, self.WORLD_WIDTH // self.snake.cell_size - 1)
            * self.snake.cell_size
        )
        random_y = (
            random.randint(0, self.WORLD_HEIGHT // self.snake.cell_size - 1)
            * self.snake.cell_size
        )

        self.food = Food(random_x, random_y)
        self.entities = [self.snake, self.food]

        self.score_text.content = "SCORE: 0"
        self.length_text.content = "LENGTH: 1"

    def restart_game(self):
        print("Restarting game...")
        self.reset_game()

    def end_game(self):
        if self.game_over:
            return

        self.game_over = True

        if self.sfx is not None:
            self.sfx.game_over.play()

    def update(self, dt):
        if self.game_over:
            return

        super().update(dt)
        self.check_world_bounds()
        self.check_collisions()
        self.check_self_collision()

    def draw(self, screen, camera, paused=False):
        screen.blit(self._get_background(screen, camera, paused), (0, 0))

        super().draw(screen, camera)

        self.score_text.content = f"SCORE: {self.snake.length - 1}"
        self.score_text.draw(screen, 10, 10)

        self.length_text.content = f"LENGTH: {self.snake.length}"
        self.length_text.draw(screen, 10, 35)

        pygame.draw.rect(
            screen,
            Colors.CYBER_PURPLE,
            (-camera.x, -camera.y, self.WORLD_WIDTH, self.WORLD_HEIGHT),
            2,
        )

        if self.game_over:
            center_x = screen.get_width() // 2
            center_y = screen.get_height() // 2

            self.game_over_text.draw_centered(screen, (center_x, center_y - 20))
            self.restart_button.rect.center = (center_x, center_y + 40)
            self.restart_button.draw(screen)

    def get_camera_target(self):
        return self.snake

    def check_world_bounds(self):
        if (
            self.snake.x < 0
            or self.snake.x >= self.WORLD_WIDTH
            or self.snake.y < 0
            or self.snake.y >= self.WORLD_HEIGHT
        ):
            self.snake.is_dead = True
            self.end_game()

    def check_collisions(self):
        # check for collision between snake and food
        if self.snake.rect.colliderect(self.food.rect):
            if self.sfx is not None:
                self.sfx.pickup.play()

            self.snake.on_collision(self.food)
            self.food.on_collision(self.snake)

            random_x = (
                random.randint(0, self.WORLD_WIDTH // self.snake.cell_size - 1)
                * self.snake.cell_size
            )
            random_y = (
                random.randint(0, self.WORLD_HEIGHT // self.snake.cell_size - 1)
                * self.snake.cell_size
            )
            self.food.respawn(random_x, random_y)

    def check_self_collision(self):
        # check for collision between snake and itself
        head = self.snake.positions[-1]
        body = self.snake.positions[:-1]

        if head in body:
            print("Game Over! Snake collided with itself.")
            print(f"head={head}, body={body}")
            self.snake.is_dead = True
            # self.game_over = True
            self.end_game()

    def handle_event(self, event):
        if self.game_over and event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            self.restart_game()
            return True

        if self.game_over:
            screen = pygame.display.get_surface()

            if screen is not None:
                consumed, clicked = self.restart_button.handle_event(event, screen)

                if clicked:
                    self.restart_game()

                return consumed

        return False

    def get_background_color(self, paused=False):
        if self.game_over:
            return Colors.CYBER_DARK_BURGUNDY
        if paused:
            return Colors.DARK_VIOLET

        return Colors.CYBER_MIDNIGHT
