import pygame

from page.colors import Colors
from page.ui.text import Text


class PauseOverlay:
    def __init__(self, alpha=150):
        self.alpha = alpha
        self.text = Text(
            "PAUSED - PRESS (P) TO RESUME",
            size=24,
            color=Colors.NEON_AMBER,
        )
        self.surface = None
        self.surface_size = None

    def draw(self, screen):
        size = screen.get_size()

        # Crear o recrear el velo si cambian las dimensiones de pantalla.
        if self.surface is None or self.surface_size != size:
            self.surface = pygame.Surface(size, pygame.SRCALPHA)
            self.surface.fill((*Colors.CYBER_MIDNIGHT, self.alpha))
            self.surface_size = size

        screen.blit(self.surface, (0, 0))

        center = (size[0] // 2, size[1] // 2)
        self.text.draw_centered(screen, center)
