import pygame
from circleshape import CircleShape
from shot import Shot
from constants import (
    PLAYER_RADIUS,
    LINE_WIDTH,
    PLAYER_TURN_SPEED,
    PLAYER_SPEED,
    PLAYER_SHOOT_SPEED,
    PLAYER_SHOOT_COOLDOWN_SECONDS,
)

class Player(CircleShape):

    def __init__(self, x: float, y: float, shot_cooldown_timer: int = 0):
        super().__init__(x=x, y=y, radius=PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown_timer = shot_cooldown_timer

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(
            surface=screen, color="white", points=self.triangle(), width=LINE_WIDTH
        )

    # in the Player class
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def rotate(self, dt: float):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt: float):
        # start with unit vector
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * (PLAYER_SPEED * dt)
        # add to players position
        self.position += rotated_with_speed_vector

    def shoot(self):
        if self.shot_cooldown_timer > 0:
            return
        self.shot_cooldown_timer = PLAYER_SHOOT_COOLDOWN_SECONDS

        shot_from_player = Shot(x=self.position.x, y=self.position.y)
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        scaled_rotated_vector = rotated_vector * PLAYER_SHOOT_SPEED
        shot_from_player.velocity = scaled_rotated_vector

    def update(self, dt: float) -> None:
        # decrease shoot timer
        self.shot_cooldown_timer -= dt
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
