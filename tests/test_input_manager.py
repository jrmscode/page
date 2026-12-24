import pygame
import pytest

from page.input.input_manager import InputManager


class PressedKeys:
    def __init__(self, pressed_keys):
        self.pressed_keys = set(pressed_keys)

    def __getitem__(self, key):
        return key in self.pressed_keys


@pytest.mark.parametrize(
    ("action", "key"),
    [
        ("LEFT", pygame.K_a),
        ("RIGHT", pygame.K_d),
        ("UP", pygame.K_w),
        ("DOWN", pygame.K_s),
    ],
)
def test_is_down_recognizes_configured_actions(monkeypatch, action, key):
    input_manager = InputManager()
    monkeypatch.setattr(pygame.key, "get_pressed", lambda: PressedKeys({key}))

    assert input_manager.bindings[action] == key
    assert input_manager.is_down(action)


def test_bindings_can_be_changed(monkeypatch):
    input_manager = InputManager()
    input_manager.bindings["LEFT"] = pygame.K_j
    monkeypatch.setattr(pygame.key, "get_pressed", lambda: PressedKeys({pygame.K_j}))

    assert input_manager.is_down("LEFT")


def test_is_down_returns_false_for_unknown_action(monkeypatch):
    input_manager = InputManager()
    monkeypatch.setattr(pygame.key, "get_pressed", lambda: PressedKeys(set()))

    assert input_manager.is_down("JUMP") is False
