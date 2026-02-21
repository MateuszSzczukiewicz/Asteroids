from __future__ import annotations

import pygame
from pygame.sprite import AbstractGroup, Sprite


class CircleShape(pygame.sprite.Sprite):
    position: pygame.Vector2
    velocity: pygame.Vector2
    radius: float

    def __init__(
        self,
        x: float,
        y: float,
        radius: float,
        *groups: AbstractGroup[Sprite],
    ) -> None:
        super().__init__(*groups)
        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        pass

    def update(self, dt: float) -> None:
        pass

    def check_collision(self, other: CircleShape) -> bool:
        distance = self.position.distance_to(other.position)
        return distance < self.radius + other.radius
