import pygame
import random
from circleshape import CircleShape
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x=x, y=y, radius=radius)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        rand_angle = random.uniform(20, 50)
        asteroid1_rotated_vec = self.velocity.rotate(rand_angle)
        asteroid2_rotated_vec = self.velocity.rotate(-rand_angle)
        smaller_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(
            x=self.position.x, y=self.position.y, radius=smaller_asteroid_radius
        )
        asteroid2 = Asteroid(
            x=self.position.x, y=self.position.y, radius=smaller_asteroid_radius
        )
        asteroid1.velocity = asteroid1_rotated_vec * 1.2
        asteroid2.velocity = asteroid2_rotated_vec * 1.2

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(
            surface=screen,
            color="white",
            center=self.position,
            radius=self.radius,
            width=LINE_WIDTH
        )

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
