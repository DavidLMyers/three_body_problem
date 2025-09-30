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

    def update(self):
        # Update logic for the planetoid can be added here
        pass

    def draw(self, screen):
        safe_radius = max(1, self.radius)  
        pygame.gfxdraw.filled_circle(screen, self.x, self.y, self.radius, (255, 255, 255, 255))
        pygame.gfxdraw.aacircle(screen, self.x, self.y, self.radius, (255, 255, 255, 150))
