import pygame
import math
from functions import *
from classes import *


def main():
    pygame.init()
    results = pygame.display.get_desktop_sizes()
    window_width, window_height = (0,0)
    for res in results:
        if res[0] + res[1] > window_width + window_height:
            window_width, window_height = res
    screen = pygame.display.set_mode((window_width - 200, window_height - 200))
    pygame.display.set_caption("Three Body Simulation")
    clock = pygame.time.Clock()

    transparent_layer = pygame.Surface((window_width - 200, window_height - 200), pygame.SRCALPHA)

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Planetoid.containers = updatable, drawable

    planetoids = []
    placement_state = 0
    current_center = None

    while True: 
        moux, mouy = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if placement_state == 0:
                    current_center = (moux, mouy)
                    placement_state = 1
                elif placement_state == 1:
                    radius_coords = (moux, mouy)
                    final_radius = math.sqrt(
                        (current_center[0] - radius_coords[0])**2 + (current_center[1] - radius_coords[1])**2
                    )

                    new_body = Planetoid(current_center[0], current_center[1], int(final_radius))
                    planetoids.append(new_body)
                    placement_state = 0
                    current_center = None


        screen.fill((0, 0, 0))
        transparent_layer.fill((0, 0, 0, 0))
        for sprite in drawable:
            sprite.draw(transparent_layer)

        if placement_state == 0:
            pygame.draw.circle(transparent_layer, (255, 255, 255, 100), (moux, mouy), 5)
        elif placement_state == 1:
            radius_coords = (moux, mouy)
            radius = math.sqrt(
                (current_center[0] - radius_coords[0])**2 + (current_center[1] - radius_coords[1])**2
            )
            pygame.draw.circle(transparent_layer, (255, 255, 255, 100), current_center, radius, 1)

        screen.blit(transparent_layer, (0, 0))
        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()
