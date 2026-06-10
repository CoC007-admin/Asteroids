from circleshape import CircleShape
import pygame
from constants import *
from logger import *
import random

class Asteroid(CircleShape):

    on_screen = 0

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, 'white', self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        Asteroid.on_screen -= 1
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        random_angle = random.uniform(20,50)

        new1 = self.velocity.rotate(random_angle)
        new2 = self.velocity.rotate(-random_angle)

        new_radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid1 = Asteroid(*self.position, new_radius)
        asteroid2 = Asteroid(*self.position, new_radius)

        asteroid1.velocity = new1 * 1.2
        asteroid2.velocity = new2 * 1.2