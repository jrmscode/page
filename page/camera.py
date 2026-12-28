class Camera:
    """A simple camera class that follows a target object."""

    def __init__(self):

        self.x = 0
        self.y = 0

    def follow(
        self,
        target,
        screen_width,
        screen_height,
        world_width,
        world_height,
        margin=64,
    ):
        if world_width < screen_width:
            self.x = -((screen_width - world_width) // 2)
        else:
            target_x = target.rect.centerx - screen_width // 2
            min_x = -margin
            max_x = world_width - screen_width + margin
            self.x = max(min_x, min(target_x, max_x))

        if world_height < screen_height:
            self.y = -((screen_height - world_height) // 2)
        else:
            target_y = target.rect.centery - screen_height // 2
            min_y = -margin
            max_y = world_height - screen_height + margin
            self.y = max(min_y, min(target_y, max_y))
