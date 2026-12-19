import pygame


class InputManager:
    def __init__(self):
        self.bindings = {
            "LEFT": pygame.K_LEFT,
            "RIGHT": pygame.K_RIGHT,
            "UP": pygame.K_UP,
            "DOWN": pygame.K_DOWN,
        }

    def is_down(self, action):
        keys = pygame.key.get_pressed()

        key = self.bindings.get(action)

        if key is None:
            return False

        return keys[key]
