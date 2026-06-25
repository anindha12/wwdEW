import pygame
import random

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("My Game")


rectangle = pygame.Rect(100, 100, 50, 50)
rec2 = pygame.Rect(200, 200, 50, 50)

rectangle_color = (0, 255, 0)
rec2_color = (255, 255, 255)

clock = pygame.time.Clock()
running = True

while running:
    clock.tick(60)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                rectangle.y -= 10
            elif event.key == pygame.K_DOWN:
                rectangle.y += 10
            elif event.key == pygame.K_LEFT:
                rectangle.x -= 10
            elif event.key == pygame.K_RIGHT:
                rectangle.x += 10
    
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, rectangle_color, rectangle)
    pygame.draw.rect(screen, rec2_color, rec2)
    pygame.display.flip()

pygame.quit()
