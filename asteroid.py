import pygame
import random
import time
import math
import asyncio
from logger import log_state, log_event
from circleshape import CircleShape
from constants import SCREEN_WIDTH, ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS
from constants import SCREEN_HEIGHT, LINE_WIDTH, PLAYER_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        icon1 = pygame.image.load("roza.png").convert_alpha()
        icon2 = pygame.image.load("gogol.png").convert_alpha()
        self.icon = random.choice([icon1, icon2])
        self.image = pygame.transform.smoothscale(self.icon, (self.radius * 2, self.radius * 2))
        
    def draw(self, screen: pygame.Surface) -> None:
        rect = self.image.get_rect(center=self.position)
        screen.blit(self.image, rect)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            bob = random.uniform(20, 50)
            velocity1 = self.velocity.rotate(bob)
            velocity2 = self.velocity.rotate(-bob)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            aster1 = Asteroid(self.position.x, self.position.y, new_radius)
            aster2 = Asteroid(self.position.x, self.position.y, new_radius)
            aster1.velocity = velocity1 * 1.2
            aster2.velocity = velocity2 * 1.2

    def bounce_off(self, other):
        delta = self.position - other.position
        distance = delta.length()
        if distance == 0:
            delta = pygame.Vector2(1, 0)
            distance = 1
        normal = delta / distance

        v1 = self.velocity.dot(normal)
        v2 = other.velocity.dot(normal)
        if v1 - v2 < 0:
            self.velocity += normal * (v2 - v1)
            other.velocity += normal * (v1 - v2)