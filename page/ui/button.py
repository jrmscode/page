import pygame


class Button:
    def __init__(
        self,
        text,
        rect,
        *,
        font_size=24,
        text_color=(255, 255, 255),
        background_color=(30, 30, 50),
        border_radius=8,
    ):
        self.text = text
        self.rect = pygame.Rect(rect)
        self.font = pygame.font.Font(None, font_size)
        self.text_color = text_color
        self.background_color = background_color
        self.border_radius = border_radius

        self.active_fingers = set()
        self.mouse_pressed = False

    def draw(self, screen):
        pygame.draw.rect(
            screen,
            self.background_color,
            self.rect,
            border_radius=self.border_radius,
        )

        text_surface = self.font.render(self.text, True, self.text_color)
        screen.blit(text_surface, text_surface.get_rect(center=self.rect.center))

    def handle_event(self, event, screen):
        """Return (event_consumed, button_clicked)."""

        if event.type == pygame.FINGERDOWN:
            pos = (
                int(event.x * screen.get_width()),
                int(event.y * screen.get_height()),
            )
            if self.rect.collidepoint(pos):
                self.active_fingers.add(event.finger_id)
                return True, True

        elif event.type == pygame.FINGERUP:
            if event.finger_id in self.active_fingers:
                self.active_fingers.remove(event.finger_id)
                return True, False

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.mouse_pressed = True
                return True, True

        elif event.type == pygame.MOUSEBUTTONUP and self.mouse_pressed:
            self.mouse_pressed = False
            return True, False

        return False, False

    def place_below(self, target_rect, gap=12):
        self.rect.midtop = (target_rect.centerx, target_rect.bottom + gap)
