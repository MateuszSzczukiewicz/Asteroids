from __future__ import annotations

import pygame
import pytest

from circleshape import CircleShape


class ConcreteShape(CircleShape):
    """Concrete implementation for testing the abstract base."""

    def draw(self, screen: pygame.Surface) -> None:
        pass


class TestCircleShape:
    def test_collision_detected_when_overlapping(self) -> None:
        a = ConcreteShape(0, 0, 10)
        b = ConcreteShape(5, 0, 10)
        assert a.check_collision(b) is True

    def test_no_collision_when_far_apart(self) -> None:
        a = ConcreteShape(0, 0, 10)
        b = ConcreteShape(100, 0, 10)
        assert a.check_collision(b) is False

    def test_collision_at_exact_boundary(self) -> None:
        a = ConcreteShape(0, 0, 10)
        b = ConcreteShape(20, 0, 10)
        assert a.check_collision(b) is False

    def test_initial_velocity_is_zero(self) -> None:
        shape = ConcreteShape(5, 5, 15)
        assert shape.velocity == pygame.Vector2(0, 0)

    def test_position_set_correctly(self) -> None:
        shape = ConcreteShape(42.0, 13.0, 5)
        assert shape.position.x == pytest.approx(42.0)
        assert shape.position.y == pytest.approx(13.0)
