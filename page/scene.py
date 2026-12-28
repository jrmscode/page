from page.colors import Colors


class Scene:
    """A scene that contains a list of entities."""

    def __init__(self):
        self.entities = []

    def update(self, dt):
        for entity in self.entities:
            entity.update(dt)

        self.check_collisions()

    def draw(self, screen, camera):
        for entity in self.entities:
            entity.draw(screen, camera)

    def check_collisions(self):
        pass

    def get_camera_target(self):
        return None

    def handle_event(self, event):
        pass

    def get_background_color(self, paused=False):
        return Colors.BLACK

    def draw_pause(self, screen):
        pass
