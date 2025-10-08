import pygame
import math
from functions import *
from classes import *
import pygame.gfxdraw
from functions import *
import time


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

    # font for pause overlay
    font = pygame.font.SysFont(None, 72)

    transparent_layer = pygame.Surface((window_width - 200, window_height - 200), pygame.SRCALPHA)

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Planetoid.containers = updatable, drawable

    planetoids = []
    placement_state = 0
    current_center = None
    planets = 0
    dt_ms = 0
    paused = False
    print_message = True
    total_time = 0
    initial_force_calc = False

    while True: 
        moux, mouy = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            # toggle pause on SPACE (non-blocking)
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                paused = not paused
                if paused:
                    print_message = True
    
            if planets != 3:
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
                        planets += 1

        dt_sec = dt_ms / 1000.0 if dt_ms > 0 else 0


        if planets == 3:
            if not initial_force_calc:
                for i in range(len(planetoids)):
                    planetoids[i].vector = pygame.math.Vector2(0, 0)
                    for j in range(len(planetoids)):
                        if i != j:
                            attraction(planetoids[i], planetoids[j])
                    planetoids[i].vector_finder()
                initial_force_calc = True
        
        if not paused and planets == 3 and dt_sec > 0 and initial_force_calc:
            for sprite in updatable:
                sprite.leapfrog_half_velocity(dt_sec)
            for sprite in updatable:
                sprite.leapfrog_full_position(dt_sec)
            for i in range(len(planetoids)):
                planetoids[i].vector = pygame.math.Vector2(0, 0)
                for j in range(len(planetoids)):
                    if i != j:
                        attraction(planetoids[i], planetoids[j])
                planetoids[i].vector_finder()
            for sprite in updatable:
                sprite.leapfrog_full_velocity(dt_sec)
            total_time += dt_sec

        
        screen.fill((0, 0, 0))
        transparent_layer.fill((0, 0, 0, 0))

        for sprite in drawable:
            sprite.draw(transparent_layer)

        time_text = font.render(f"Sim Time: {total_time:.2f} s | FPS: {clock.get_fps():.0f}", True, (255, 255, 255))
        screen.blit(time_text, (10, 10))

        if paused:
            if print_message:
                if planetoids:
                    print(f"--- DEBUG DATA (Time: {total_time:.2f} s) ---")
                    print("planetoid 0 vectors (F(t+dt) sum):")
                    print(planetoids[0].vector)
                    print("velocity (V(t+dt)):")
                    print(planetoids[0].velocity)
                    print("x,y (X(t+dt)):")
                    print(planetoids[0].x, planetoids[0].y)
                print_message = False

            pause_text = font.render("PAUSED", True, (255, 0, 0))
            text_rect = pause_text.get_rect(center=(window_width//2 - 100, window_height//2 - 100))
            transparent_layer.blit(pause_text, text_rect)

        if planets != 3:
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

        dt_ms = clock.tick(60) 


if __name__ == "__main__":
    main()
