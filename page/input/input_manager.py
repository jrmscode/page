import pygame

from .touch_input import TouchInput


class InputManager:
    def __init__(self):
        self.bindings = {
            "LEFT": pygame.K_a,
            "RIGHT": pygame.K_d,
            "UP": pygame.K_w,
            "DOWN": pygame.K_s,
        }

        self.touch = TouchInput()
        self.pending_touch_actions = set()

    def handle_event(self, event):
        action = self.touch.handle_event(event)

        if action is not None:
            self.pending_touch_actions.add(action)

    def consume_pending_touch_actions(self, action):
        if action in self.pending_touch_actions:
            self.pending_touch_actions.remove(action)
            return True

        return False

    def is_down(self, action):
        keys = pygame.key.get_pressed()

        key = self.bindings.get(action)

        if key is None:
            return False

        return keys[key]
