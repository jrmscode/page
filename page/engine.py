import asyncio
import time

import pygame

from page.camera import Camera
from page.colors import Colors
from page.ui.button import Button
from page.ui.pause_overlay import PauseOverlay

from .input.input_manager import InputManager


class Engine:
    """The main game engine that handles the game loop and rendering."""

    def __init__(self, width=320, height=180, title="PAGE"):
        # pygame setup
        pygame.init()

        self.sfx = None

        self.profile_timer = 0.0
        self.profile_frames = 0

        self.total_update_ms = 0.0
        self.total_draw_ms = 0.0
        self.total_flip_ms = 0.0

        self.paused = False
        self.pause_overlay = PauseOverlay()
        self.width = width
        self.height = height

        self.screen = pygame.display.set_mode((width, height))

        self.pause_button = Button(
            "PAUSE",
            (0, 0, 220, 52),
            font_size=24,
            background_color=Colors.DARK_VIOLET,
            text_color=Colors.CYBER_CYAN,
        )

        pygame.display.set_caption(title)
        self.clock = pygame.time.Clock()
        self.running = True

        self.scene = None
        self.camera = Camera()

        self.input = InputManager()

    def process_input(self):

        self.pause_button.rect.midbottom = (
            self.screen.get_width() // 2,
            self.screen.get_height() - 12,
        )

        pointer_events = (
            pygame.FINGERDOWN,
            pygame.FINGERUP,
            pygame.MOUSEBUTTONDOWN,
            pygame.MOUSEBUTTONUP,
        )

        for event in pygame.event.get():
            if self.sfx is not None:
                if event.type in (
                    pygame.FINGERDOWN,
                    pygame.MOUSEBUTTONDOWN,
                    pygame.KEYDOWN,
                ):
                    self.sfx.unlock()

            if event.type in pointer_events:
                if event.type in (
                    pygame.MOUSEBUTTONDOWN,
                    pygame.MOUSEBUTTONUP,
                ) and getattr(event, "touch", False):
                    continue

                consumed, clicked = self.pause_button.handle_event(event, self.screen)

                if clicked:
                    self.toggle_pause()
                    print("PAUSED:", self.paused)

                if consumed:
                    continue

                if self.scene is not None and self.scene.handle_event(event):
                    print("EVENT CONSUMED BY SCENE")
                    continue

                print("SENDING EVENT TO INPUT MANAGER")
                self.input.handle_event(event)
                continue

            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                    print("Exiting game...")
                elif event.key == pygame.K_p:
                    self.toggle_pause()
                    print("Game paused." if self.paused else "Game resumed.")
                elif self.scene is not None and not self.paused:
                    self.scene.handle_event(event)

    def toggle_pause(self):
        self.paused = not self.paused

        if self.sfx is not None:
            sound = self.sfx.pause_on if self.paused else self.sfx.pause_off
            sound.play()

    async def start(self):
        print("ENGINE START:", id(self))

        # poll events and update the screen
        while self.running:
            dt = self.clock.tick(0) / 1000.0

            # process input events
            self.process_input()

            start = time.perf_counter()

            # update and draw the scene
            if not self.paused:
                self.scene.update(dt)

            update_ms = (time.perf_counter() - start) * 1000

            start = time.perf_counter()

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

            if not self.scene.draws_own_background:
                # clear the screen
                self.screen.fill(self.scene.get_background_color(self.paused))

            # draw the scene
            self.scene.draw(self.screen, self.camera, self.paused)

            draw_ms = (time.perf_counter() - start) * 1000

            if self.paused:
                self.pause_overlay.draw(self.screen)

            self.pause_button.text = "RESUME" if self.paused else "PAUSE"
            self.pause_button.draw(self.screen)

            start = time.perf_counter()

            # update the display
            pygame.display.flip()

            flip_ms = (time.perf_counter() - start) * 1000

            self.total_update_ms += update_ms
            self.total_draw_ms += draw_ms
            self.total_flip_ms += flip_ms

            self.profile_frames += 1
            self.profile_timer += dt

            if pygame.time.get_ticks() % 1000 < 20:  # Print FPS every second
                print(f"FPS: {self.clock.get_fps():.2f}")

            if self.profile_timer >= 1.0:
                frames = self.profile_frames

                print(
                    f"FPS: {self.clock.get_fps():.1f} | "
                    f"Update: {self.total_update_ms / frames:.2f} ms | "
                    f"Draw: {self.total_draw_ms / frames:.2f} ms | "
                    f"Flip: {self.total_flip_ms / frames:.2f} ms"
                )

                self.profile_timer = 0.0
                self.profile_frames = 0

                self.total_update_ms = 0.0
                self.total_draw_ms = 0.0
                self.total_flip_ms = 0.0

            await asyncio.sleep(0)  # Yield control to the event loop

        pygame.quit()

    def load_scene(self, scene):
        """Load a new scene into the engine."""
        self.scene = scene
