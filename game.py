import pygame

# Initialize pygame
pygame.init()

# Create the game window (Width, Height)
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("My Game")

# Define shapes using Pygame Rectangles
rectangle = pygame.Rect(100, 100, 50, 50)
circle_rect = pygame.Rect(200, 200, 50, 50)  # Fixed the spelling typo
polygon_rect = pygame.Rect(300, 300, 50, 50)

# Game Loop (Keeps the window open and handles closing it)
running = True
while running:
    # 1. Handle Events (Like clicking the 'X' button)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. Clear the screen (Fills it with black so old drawings disappear)
    screen.fill((0, 0, 0))

    # 3. Draw Shapes
    # Green Rectangle
    pygame.draw.rect(screen, (0, 255, 0), rectangle)
    
    # Red Circle
    pygame.draw.circle(screen, (255, 0, 0), circle_rect.center, 25)
    
    # Blue Triangle
    points = [
        (polygon_rect.x, polygon_rect.y), 
        (polygon_rect.x + 50, polygon_rect.y), 
        (polygon_rect.x + 25, polygon_rect.y - 50)
    ]
    pygame.draw.polygon(screen, (0, 0, 255), points)

    # 4. Refresh the display to show your drawings
    pygame.display.flip()

# Clean up and close the window safely
pygame.quit()
