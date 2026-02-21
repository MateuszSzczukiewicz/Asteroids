from __future__ import annotations

import pygame
from pygame.sprite import AbstractGroup, Sprite

from circleshape import CircleShape
from constants import (
    PLAYER_RADIUS,
    PLAYER_SHOOT_COOLDOWN,
    PLAYER_SHOT_SPEED,
    PLAYER_SPEED,
    PLAYER_TURN_SPEED,
    SHOT_RADIUS,
)
from shot import Shot


class Player(CircleShape):
    rotation: float
    timer: float

    def __init__(
        self,
        x: float,
        y: float,
        drawable: AbstractGroup[Sprite],
        updatable: AbstractGroup[Sprite],
        bullets: AbstractGroup[Sprite],
    ) -> None:
        super().__init__(x, y, PLAYER_RADIUS, drawable, updatable)
        self.rotation = 0.0
        self.timer = PLAYER_SHOOT_COOLDOWN
        self.bullets = bullets

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(screen, pygame.Color("white"), self.triangle(), 2)

    def rotate(self, dt: float) -> None:
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt: float) -> None:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()

        self.timer -= dt

    def shoot(self) -> None:
        if self.timer > 0:
            return
        shot = Shot(self.position, SHOT_RADIUS, self.bullets, *self.groups())
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        shot.velocity = forward * PLAYER_SHOT_SPEED
        self.timer = PLAYER_SHOOT_COOLDOWN
