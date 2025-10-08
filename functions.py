import pygame
import math

def attraction(planet1, planet2):
    """Calculate the gravitational attraction between two planets.

    Args:
        planet1 (Planet): The first planet.
        planet2 (Planet): The second planet.

    Returns:
        float: The gravitational attraction between the two planets.
    """
    G_SCALER = 1.0e10

    G = 6.67430e-11 * G_SCALER  # Gravitational constant in m^3 kg^-1 s^-2
    distance = ((planet2.x - planet1.x) ** 2 + (planet2.y - planet1.y) ** 2) ** 0.5
    
    min_distance = (planet1.radius + planet2.radius) * 1.5 
    if distance < min_distance:
        distance = min_distance
    if distance == 0:
        return 0 

    force = G * (planet1.mass * planet2.mass) / (distance**2)
    p1_to_p2 = pygame.math.Vector2(planet2.x - planet1.x, planet2.y - planet1.y).normalize() * force
    planet1.vectors[planet2] = p1_to_p2
    planet2.vectors[planet1] = -p1_to_p2
