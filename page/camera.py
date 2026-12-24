class Camera:
    """A simple camera class that follows a target object."""

    def __init__(self):

        self.x = 0
        self.y = 0

    def follow(self, target, screen_width, screen_height, world_width, world_height):
        if world_width <= screen_width:
            self.x = -((screen_width - world_width) // 2)
        else:
            target_x = target.rect.centerx - screen_width // 2
            self.x = max(0, min(target_x, world_width - screen_width))

        if world_height <= screen_height:
            self.y = -((screen_height - world_height) // 2)
        else:
            target_y = target.rect.centery - screen_height // 2
            self.y = max(0, min(target_y, world_height - screen_height))

        # target_x = target.rect.centerx - screen_width // 2
        # target_y = target.rect.centery - screen_height // 2

        # max_x = max(0, world_width - screen_width)
        # max_y = max(0, world_height - screen_height)

        # self.x = max(0, min(target_x, max_x))
        # self.y = max(0, min(target_y, max_y))
