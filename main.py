from __future__ import annotations

import sys
from typing import cast

import pygame
from pygame.sprite import Group, Sprite

from asteroidfield import AsteroidField
from circleshape import CircleShape
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from player import Player


def main() -> None:
    print("Starting Asteroids")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids")
    clock = pygame.time.Clock()
    dt: float = 0.0

    updatable: Group[Sprite] = Group()
    drawable: Group[Sprite] = Group()
    asteroids: Group[Sprite] = Group()
    bullets: Group[Sprite] = Group()

    player = Player(
        SCREEN_WIDTH / 2.0, SCREEN_HEIGHT / 2.0, drawable, updatable, bullets
    )
    AsteroidField(asteroids, drawable, updatable)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill((0, 0, 0))

        for sprite in drawable:
            cast(CircleShape, sprite).draw(screen)

        updatable.update(dt)

        for asteroid_sprite in asteroids:
            asteroid = cast(CircleShape, asteroid_sprite)
            for bullet_sprite in bullets:
                bullet = cast(CircleShape, bullet_sprite)
                if asteroid.check_collision(bullet):
                    asteroid.split()
                    bullet_sprite.kill()

            if asteroid.check_collision(player):
                print("Game Over")
                sys.exit()

        pygame.display.flip()
        dt = clock.tick(60) / 1000.0


if __name__ == "__main__":
    main()
