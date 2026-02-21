from __future__ import annotations

from collections.abc import Generator

import pygame
import pytest


@pytest.fixture(autouse=True)
def pygame_init() -> Generator[None, None, None]:
    """Initialize pygame for tests that need it."""
    pygame.init()
    yield
    pygame.quit()
