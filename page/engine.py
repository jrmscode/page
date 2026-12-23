import asyncio

import pygame

from page.camera import Camera

from .input.input_manager import InputManager


class Engine:
    """The main game engine that handles the game loop and rendering."""

    def __init__(self, width=320, height=180, title="PAGE"):

        # pygame setup
        pygame.init()

        self.paused = False

        self.width = width
        self.height = height

        self.screen = pygame.display.set_mode((width, height))

        pygame.display.set_caption(title)
        self.clock = pygame.time.Clock()
        self.running = True

        self.scene = None
        self.camera = Camera()

        self.input = InputManager()

    def process_input(self):
        for event in pygame.event.get():
            self.input.handle_event(event)

            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                    print("Exiting game...")
                elif event.key == pygame.K_p:
                    self.paused = not self.paused
                    print("Game paused." if self.paused else "Game resumed.")
                elif self.scene is not None and not self.paused:
                    self.scene.handle_event(event)

    async def start(self):
        print("ENGINE START:", id(self))

        # poll events and update the screen
        while self.running:
            # process input events
            self.process_input()

            # update and draw the scene
            if not self.paused:
                self.scene.update()

            # update the camera to follow the player
            target = self.scene.get_camera_target()

            if target is not None:
                self.camera.follow(
                    target,
                    self.width,
                    self.height,
                    self.scene.WORLD_WIDTH,
                    self.scene.WORLD_HEIGHT,
                )
            else:
                self.camera.x = 0
                self.camera.y = 0

            # clear the screen
            self.screen.fill(self.scene.get_background_color(self.paused))

            # draw the scene
            self.scene.draw(self.screen, self.camera)

            if self.paused:
                self.scene.draw_pause(self.screen)

            # update the display
            pygame.display.flip()

            if pygame.time.get_ticks() % 1000 < 20:  # Print FPS every second
                print(f"FPS: {self.clock.get_fps():.2f}")
                print(
                    "RENDER:",
                    "scene=",
                    id(self.scene),
                    "surface=",
                    id(self.screen),
                    "game_over=",
                    self.scene.game_over,
                )

            # limit the frame rate to 60 frames per second
            self.clock.tick(60)

            await asyncio.sleep(0)  # Yield control to the event loop

        pygame.quit()

    def load_scene(self, scene):
        """Load a new scene into the engine."""
        self.scene = scene
