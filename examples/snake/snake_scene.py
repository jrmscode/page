import pygame
import random
from page.scene import Scene
from .snake import Snake
from .food import Food
from page.colors import Colors
from page.ui.text import Text


class SnakeScene(Scene):
    """ Represents the game scene for the snake game. """

    WORLD_WIDTH = 640
    WORLD_HEIGHT = 640

    def __init__(self):
        super().__init__()

        self.snake = Snake(100, 100)
        self.entities.append(self.snake)
        self.food = Food(320, 320)
        self.entities.append(self.food)
        self.game_over = False
        self.score_text = Text(
            "Score: 0", color=Colors.CYBER_CYAN
            )


    def update(self):
        if self.game_over:
            return
        
        super().update()
        self.check_world_bounds()
        self.check_collisions()
        self.check_self_collision()


    def draw(self, screen, camera):
        super().draw(screen, camera)

        self.score_text.content = f"Score: {self.snake.length - 1}"
        self.score_text.draw(screen, 10, 10)

        pygame.draw.rect(
            screen, 
            Colors.CYBER_PURPLE, 
            (0 - camera.x, 0 - camera.y, self.WORLD_WIDTH, self.WORLD_HEIGHT), 2)


    def get_camera_target(self):
        return self.snake


    def check_world_bounds(self):
        if (
            self.snake.x < 0 
            or self.snake.x >= self.WORLD_WIDTH 
            or self.snake.y < 0 
            or self.snake.y >= self.WORLD_HEIGHT
        ):
            self.game_over = True


    def check_collisions(self):
        # check for collision between snake and food
        if self.snake.rect.colliderect(self.food.rect):
            self.snake.on_collision(self.food)
            self.food.on_collision(self.snake)

            random_x = random.randint(0, self.WORLD_WIDTH // self.snake.cell_size - 1) * self.snake.cell_size
            random_y = random.randint(0, self.WORLD_HEIGHT // self.snake.cell_size - 1) * self.snake.cell_size
            self.food.respawn(random_x, random_y)


    def check_self_collision(self):
        # check for collision between snake and itself
        head = self.snake.positions[-1]
        body = self.snake.positions[:-1]

        if head in body:
            print("Game Over! Snake collided with itself.")
            print(f"head={head}, body={body}")
            self.snake.is_dead = True
            self.game_over = True
    