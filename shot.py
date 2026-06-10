from circleshape import CircleShape
import pygame
from constants import *

class Shot(CircleShape):

    time_on_screen = 0

    def __init__(self, x, y, radius=SHOT_RADIUS):
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.surface):
        pygame.draw.circle(screen, 'white', self.position, SHOT_RADIUS, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)
        self.time_on_screen += dt
        if self.time_on_screen >= MAX_SHOT_LIFE_SECONDS:
            self.kill()
    