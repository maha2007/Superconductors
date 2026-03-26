import pygame
import sys
import math
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Electron Displacement upon Collision")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)  # Color for ions

# Lattice settings
lattice_spacing = 50
lattice_rows = HEIGHT // lattice_spacing
lattice_cols = WIDTH // lattice_spacing
# Original and current lattice positions
lattice_ions = [[(col * lattice_spacing, row * lattice_spacing) for col in range(lattice_cols)] for row in range(lattice_rows)]

# Electron settings
electron_radius = 5
initial_electron_speed = 2
# Multiple electrons - starting positions and velocities
electrons = [{'pos': (0, lattice_spacing / 2 + i * lattice_spacing * 2), 'vel': (initial_electron_speed, 0)} for i in range(6)]

# Simulation settings
frame_rate = 60
clock = pygame.time.Clock()

# Oscillation settings
oscillation_amplitude = 10
oscillation_frequency = 0.2

# Collision settings
collision_distance = 25  # Distance at which a collision occurs
electron_collision_angle_variation = math.pi / 2  # Max angle variation upon collision

# Function to draw lattice with oscillation
def draw_lattice(tick):
    for row in lattice_ions:
        for x, y in row:
            oscillated_x = x + oscillation_amplitude * math.sin(tick * oscillation_frequency + x)
            oscillated_y = y + oscillation_amplitude * math.cos(tick * oscillation_frequency + y)
            pygame.draw.circle(screen, RED, (int(oscillated_x), int(oscillated_y)), 3)

# Function to draw electrons
def draw_electrons():
    for e in electrons:
        x, y = e['pos']
        pygame.draw.circle(screen, BLUE, (int(x), int(y)), electron_radius)

# Function to update electron positions and check for collisions
def update_electrons(tick):
    for e in electrons:
        x, y = e['pos']
        vx, vy = e['vel']
        
        # Check for collisions and adjust velocity if needed
        for row in lattice_ions:
            for ox, oy in row:
                oscillated_x = ox + oscillation_amplitude * math.sin(tick * oscillation_frequency + ox)
                oscillated_y = oy + oscillation_amplitude * math.cos(tick * oscillation_frequency + oy)
                distance = math.sqrt((x - oscillated_x) ** 2 + (y - oscillated_y) ** 2)
                if distance < collision_distance:
                    # Change electron velocity direction randomly within a range
                    angle = math.atan2(vy, vx) + random.uniform(-electron_collision_angle_variation, electron_collision_angle_variation)
                    e['vel'] = (initial_electron_speed * math.cos(angle), initial_electron_speed * math.sin(angle)) if initial_electron_speed * math.cos(angle) >0 else (random.random(), initial_electron_speed * math.sin(angle))
                    break  # Only handle one collision at a time
        
        # Update electron position
        e['pos'] = (x + vx, y + vy)
        if e['pos'][0] > WIDTH or e['pos'][0] < 0 or e['pos'][1] > HEIGHT or e['pos'][1] < 0:
            # Reset electron to the left side if it goes off-screen
            e['pos'] = (0, random.randint(0, HEIGHT))
            e['vel'] = (initial_electron_speed, 0)

# Main loop
def main():
    tick = 0
    while True:
        screen.fill(BLACK)
        draw_lattice(tick)
        draw_electrons()
        
        # Check for events
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                return 0

        update_electrons(tick)

        pygame.display.flip()
        clock
        clock.tick(frame_rate)
        tick += 1

