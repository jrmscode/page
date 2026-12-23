import pygame
import pytest

from page.input.touch_input import TouchInput


def finger_event(event_type, finger_id, x, y):
    return pygame.event.Event(
        event_type,
        finger_id=finger_id,
        x=x,
        y=y,
    )


@pytest.mark.parametrize(
    ("start", "end", "expected_action"),
    [
        ((0.2, 0.5), (0.4, 0.5), "RIGHT"),
        ((0.4, 0.5), (0.2, 0.5), "LEFT"),
        ((0.5, 0.4), (0.5, 0.2), "UP"),
        ((0.5, 0.2), (0.5, 0.4), "DOWN"),
    ],
)
def test_swipe_returns_direction_action(start, end, expected_action):
    touch_input = TouchInput()
    finger_id = 1

    result_down = touch_input.handle_event(
        finger_event(pygame.FINGERDOWN, finger_id, *start)
    )
    result_up = touch_input.handle_event(
        finger_event(pygame.FINGERUP, finger_id, *end)
    )

    assert result_down is None
    assert result_up == expected_action


def test_swipe_below_threshold_returns_none():
    touch_input = TouchInput(threshold=0.05)
    finger_id = 1

    touch_input.handle_event(finger_event(pygame.FINGERDOWN, finger_id, 0.2, 0.5))
    result = touch_input.handle_event(
        finger_event(pygame.FINGERUP, finger_id, 0.24, 0.5)
    )

    assert result is None


def test_finger_up_without_matching_finger_down_returns_none():
    touch_input = TouchInput()

    result = touch_input.handle_event(
        finger_event(pygame.FINGERUP, 7, 0.8, 0.5)
    )

    assert result is None


def test_non_touch_event_returns_none():
    touch_input = TouchInput()

    result = touch_input.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_a))

    assert result is None