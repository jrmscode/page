import pygame


class InputManager:
    def __init__(self):
        self.bindings = {
            "LEFT": pygame.K_a,
            "RIGHT": pygame.K_d,
            "UP": pygame.K_w,
            "DOWN": pygame.K_s,
        }

    def is_down(self, action):
        keys = pygame.key.get_pressed()

        key = self.bindings.get(action)

        if key is None:
            return False

        return keys[key]
