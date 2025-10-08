import pygame
import pygame.gfxdraw

class Planetoid(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        if hasattr(self, 'containers'):
            super().__init__(self.containers)
        else:
            super().__init__()
        self.x = x
        self.y = y
        self.radius = radius
        self.mass = 3.14 * (radius ** 2)  * 5.5
        self.vectors = {}
        self.vector = pygame.math.Vector2(0, 0)
        self.velocity = pygame.math.Vector2(0, 0)

    def update(self, dt):
        self.vector_finder()
        self.velocity_finder(dt)
        self.move()

    def draw(self, screen):
        safe_radius = max(1, self.radius)
        #print(type(self.x), type(self.y), type(safe_radius))
        pygame.gfxdraw.filled_circle(screen, int(self.x), int(self.y), self.radius, (255, 255, 255, 255))
        pygame.gfxdraw.aacircle(screen, int(self.x), int(self.y), self.radius, (255, 255, 255, 150))

    def vector_finder(self):
        total_vector = pygame.math.Vector2(0, 0)
        for vec in self.vectors.values():
            total_vector += vec
        self.vector = total_vector
        self.vectors = {}

    def leapfrog_half_velocity(self, dt):
        dt = dt / 2
        self.velocity[0] += (self.vector[0]/self.mass) * dt
        self.velocity[1] += (self.vector[1]/self.mass) * dt

    def leapfrog_full_position(self, dt):
        self.x += self.velocity[0] * dt
        self.y += self.velocity[1] * dt

    def leapfrog_full_velocity(self, dt):
        dt = dt / 2
        self.velocity[0] += (self.vector[0]/self.mass) * dt
        self.velocity[1] += (self.vector[1]/self.mass) * dt
