import pygame


class TouchInput:
    def __init__(self, threshold=0.05):
        self.threshold = threshold
        self.start_positions = {}

    def handle_event(self, event):
        if event.type == pygame.FINGERDOWN:
            self.start_positions[event.finger_id] = (
                event.x,
                event.y,
            )

        elif event.type == pygame.FINGERUP:
            start = self.start_positions.pop(event.finger_id, None)

            if start is None:
                return None

            dx = event.x - start[0]
            dy = event.y - start[1]

            if max(abs(dx), abs(dy)) < self.threshold:
                return None

            if abs(dx) > abs(dy):
                return "RIGHT" if dx > 0 else "LEFT"

            return "DOWN" if dy > 0 else "UP"

        return None
