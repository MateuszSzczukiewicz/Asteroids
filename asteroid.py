from __future__ import annotations

import random

import pygame
from pygame.sprite import AbstractGroup, Sprite

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    width: int

    def __init__(
        self,
        x: float,
        y: float,
        radius: float,
        *groups: AbstractGroup[Sprite],
    ) -> None:
        super().__init__(x, y, radius, *groups)
        self.width = 2

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(
            screen,
            pygame.Color("white"),
            self.position,
            self.radius,
            self.width,
        )

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        random_angle = random.uniform(20, 50)
        first_vector = self.velocity.rotate(random_angle)
        second_vector = self.velocity.rotate(-random_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        first_asteroid = Asteroid(
            self.position.x, self.position.y, new_radius, *self.groups()
        )
        second_asteroid = Asteroid(
            self.position.x, self.position.y, new_radius, *self.groups()
        )

        first_asteroid.velocity = first_vector * 1.2
        second_asteroid.velocity = second_vector * 1.2
