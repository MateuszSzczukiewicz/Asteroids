from __future__ import annotations

import pygame
from pygame.sprite import AbstractGroup, Sprite

from circleshape import CircleShape


class Shot(CircleShape):
    def __init__(
        self,
        position: pygame.Vector2,
        radius: float,
        *groups: AbstractGroup[Sprite],
    ) -> None:
        super().__init__(position.x, position.y, radius, *groups)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, pygame.Color("white"), self.position, self.radius)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
