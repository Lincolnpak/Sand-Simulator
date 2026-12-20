import pygame
from random import randint

WIDTH = 600
HEIGHT = 400

#Init
pygame.init()
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Sand Simulator")
clock=pygame.time.Clock()
running=True

SAND = [
    (250, 200, 90),
    (250, 200, 100),
    (240, 200, 90)
]

sand = []

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running=False
    screen.fill("black")

    #game here
    buttons = pygame.mouse.get_pressed()
    if buttons[0]:
        x, y = pygame.mouse.get_pos()
        color_id = randint(0,0)
        pygame.draw.rect(screen, SAND[color_id], (x, y, 5, 5))
        sand.append((x, y, color_id))
    #falling sand
    for block in sand:
        x = block[0]
        y = block[1]
        color_id = block[2]
        if (x, y + 1, color_id) not in sand and y + 1 <= HEIGHT:
            sand.remove(block)
            y += 1
            sand.append((x, y, color_id))
        
        pygame.draw.rect(screen, SAND[color_id], (x, y, 5, 5))

    pygame.display.flip()

    clock.tick(30)
pygame.quit()