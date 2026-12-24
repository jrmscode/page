import pygame


class Text:
    def __init__(self, content, size=24, color=(255, 255, 255)):
        self.content = content
        self.color = color
        self.font = pygame.font.Font(None, size)

    def draw(self, screen, x, y):
        surface = self.font.render(self.content, True, self.color)
        screen.blit(surface, (x, y))

    def draw_centered(self, screen, center):
        surface = self.font.render(self.content, True, self.color)
        rect = surface.get_rect(center=center)
        screen.blit(surface, rect)
