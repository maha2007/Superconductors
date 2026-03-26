import pygame
import sys
import math

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cooper Pair Simulation")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

# Lattice settings
lattice_spacing = 50
lattice_rows = HEIGHT // lattice_spacing
lattice_cols = WIDTH // lattice_spacing
# Original and current lattice positions
lattice_ions = [[(col * lattice_spacing, row * lattice_spacing) for col in range(lattice_cols)] for row in range(lattice_rows)]
current_ions_positions = [[(x, y) for x, y in row] for row in lattice_ions]

# Electron settings
electron_radius = 5
electron_speed = 2
# Multiple electrons - starting positions
electrons = [(0, lattice_spacing / 2 + i * lattice_spacing * 2) for i in range(6)]

# Simulation settings
frame_rate = 60
clock = pygame.time.Clock()

# Function to draw lattice
def draw_lattice():
    for row in current_ions_positions:
        for x, y in row:
            pygame.draw.circle(screen, WHITE, (int(x), int(y)), 3)

# Function to draw electrons
def draw_electrons():
    for x, y in electrons:
        pygame.draw.circle(screen, BLUE, (int(x), int(y)), electron_radius)

# Function to update lattice ions position based on multiple electrons
def update_ions():
    attraction_strength = 0.5
    repulsion_strength = 2.5
    for row_index, row in enumerate(lattice_ions):
        for ion_index, (original_x, original_y) in enumerate(row):
            x, y = current_ions_positions[row_index][ion_index]
            # Determine closest electron
            closest_distance = WIDTH  # Start with max possible distance
            for electron_x, electron_y in electrons:
                distance = math.sqrt((electron_x - x) ** 2 + (electron_y - y) ** 2)
                if distance < closest_distance:
                    closest_distance = distance
                    direction_x = (electron_x - x) / distance
                    direction_y = (electron_y - y) / distance
            if closest_distance < 60:
                new_x = x + direction_x * attraction_strength * math.exp(-closest_distance / 50)
                new_y = y + direction_y * attraction_strength * math.exp(-closest_distance / 50)
            else:
                direction_x = (original_x - x) / (closest_distance + 1)  # Avoid division by zero
                direction_y = (original_y - y) / (closest_distance + 1)
                new_x = x + direction_x * repulsion_strength
                new_y = y + direction_y * repulsion_strength
            current_ions_positions[row_index][ion_index] = (new_x, new_y)

# Main loop
def main():
    global electrons
    counter = 0
    while True:
        screen.fill(BLACK)
        draw_lattice()
        draw_electrons()
        
        # Check for events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Update electrons position
        new_electrons = []
        #electrons = [(x + electron_speed, y) if x + electron_speed < WIDTH for x, y in electrons]
        for i in (electrons):
            if i[0] + electron_speed < WIDTH:
                new_electrons.append((i[0]+electron_speed,i[1]))
        electrons = new_electrons
        counter +=1 
        if counter/80 > 1:
            for i in range(6):
                electrons.append((0, lattice_spacing / 2 + i * lattice_spacing * 2))
                counter = 0
        update_ions()

        pygame.display.flip()
        clock.tick(frame_rate)

