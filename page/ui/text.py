import pygame


class Text:
    def __init__(self, content, size=24, color=(255, 255, 255)):
        self.content = content
        self.color = color
        self.font = pygame.font.Font(None, size)
        self._surface = None
        self._cached_content = None
        self._cached_color = None

    def _get_surface(self):
        if (
            self._surface is None
            or self.content != self._cached_content
            or self.color != self._cached_color
        ):
            self._surface = self.font.render(self.content, True, self.color)
            self._cached_content = self.content
            self._cached_color = self.color

        return self._surface

    def draw(self, screen, x, y):
        screen.blit(self._get_surface(), (x, y))

    def draw_centered(self, screen, center):
        surface = self._get_surface()
        rect = surface.get_rect(center=center)
        screen.blit(surface, rect)
