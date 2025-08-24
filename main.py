import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("PyGame Elements Showcase")

# Colors
BACKGROUND = (20, 30, 40)
PRIMARY = (70, 130, 180)
SECONDARY = (220, 120, 70)
ACCENT = (50, 200, 150)
TEXT_COLOR = (240, 240, 240)
HIGHLIGHT = (255, 215, 0)

# Fonts
title_font = pygame.font.SysFont("Arial", 48, bold=True)
normal_font = pygame.font.SysFont("Arial", 24)
small_font = pygame.font.SysFont("Arial", 18)

# Rectangle properties
rectangles = []
for i in range(5):
    rect = {
        "x": random.randint(50, WIDTH - 150),
        "y": random.randint(50, HEIGHT - 150),
        "width": random.randint(50, 150),
        "height": random.randint(50, 150),
        "color": (random.randint(50, 200), random.randint(50, 200), random.randint(50, 200)),
        "speed": [random.choice([-2, -1, 1, 2]), random.choice([-2, -1, 1, 2])]
    }
    rectangles.append(rect)

# Game loop
clock = pygame.time.Clock()
running = True

while running:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_SPACE:
                # Add a new rectangle on space press
                new_rect = {
                    "x": random.randint(50, WIDTH - 150),
                    "y": random.randint(50, HEIGHT - 150),
                    "width": random.randint(50, 150),
                    "height": random.randint(50, 150),
                    "color": (random.randint(50, 200), random.randint(50, 200), random.randint(50, 200)),
                    "speed": [random.choice([-2, -1, 1, 2]), random.choice([-2, -1, 1, 2])]
                }
                rectangles.append(new_rect)
    
    # Update rectangle positions
    for rect in rectangles:
        rect["x"] += rect["speed"][0]
        rect["y"] += rect["speed"][1]
        
        # Bounce off the edges
        if rect["x"] <= 0 or rect["x"] + rect["width"] >= WIDTH:
            rect["speed"][0] *= -1
        if rect["y"] <= 0 or rect["y"] + rect["height"] >= HEIGHT:
            rect["speed"][1] *= -1
    
    # Get mouse position for interactivity
    mouse_x, mouse_y = pygame.mouse.get_pos()
    
    # Drawing
    screen.fill(BACKGROUND)
    
    # Draw grid pattern in background
    for x in range(0, WIDTH, 25):
        pygame.draw.line(screen, (30, 40, 50), (x, 0), (x, HEIGHT), 1)
    for y in range(0, HEIGHT, 25):
        pygame.draw.line(screen, (30, 40, 50), (0, y), (WIDTH, y), 1)
    
    # Draw rectangles
    for rect in rectangles:
        pygame.draw.rect(screen, rect["color"], 
                        (rect["x"], rect["y"], rect["width"], rect["height"]))
        
        # Draw rectangle border
        pygame.draw.rect(screen, (255, 255, 255), 
                        (rect["x"], rect["y"], rect["width"], rect["height"]), 2)
    
    # Draw a special highlighted rectangle that follows the mouse
    pygame.draw.rect(screen, HIGHLIGHT, (mouse_x - 25, mouse_y - 25, 50, 50), 3)
    
    # Draw text elements
    title_text = title_font.render("PyGame Elements", True, TEXT_COLOR)
    screen.blit(title_text, (WIDTH // 2 - title_text.get_width() // 2, 20))
    
    subtitle_text = normal_font.render("Rectangles and Text Demo", True, ACCENT)
    screen.blit(subtitle_text, (WIDTH // 2 - subtitle_text.get_width() // 2, 80))
    
    # Draw info box
    pygame.draw.rect(screen, (40, 50, 60), (10, HEIGHT - 120, WIDTH - 20, 110), 0, 10)
    pygame.draw.rect(screen, PRIMARY, (10, HEIGHT - 120, WIDTH - 20, 110), 2, 10)
    
    info_text = small_font.render("Rectangles: " + str(len(rectangles)), True, TEXT_COLOR)
    screen.blit(info_text, (30, HEIGHT - 100))
    
    instruction_text = small_font.render("Press SPACE to add more rectangles | Press ESC to quit", True, SECONDARY)
    screen.blit(instruction_text, (30, HEIGHT - 70))
    
    footer_text = small_font.render("Move your mouse to see the highlighted rectangle follow", True, TEXT_COLOR)
    screen.blit(footer_text, (30, HEIGHT - 40))
    
    # Update the display
    pygame.display.flip()
    
    # Control the frame rate
    clock.tick(60)

# Quit the game
pygame.quit()
sys.exit()