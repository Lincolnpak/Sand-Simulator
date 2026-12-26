import pygame
from random import randint

WIDTH = 400
HEIGHT = 400

#Init
pygame.init()
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Sand Simulator")
clock=pygame.time.Clock()
running=True

BLOCK = [
    (0, 0, 0), #NOTHING
    (240, 200, 90), #SAND
]
c = [[0] * (WIDTH//5) for _ in range(HEIGHT//5)]

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running=False
    screen.fill("black")
    
    #game here
    buttons = pygame.mouse.get_pressed()
    if buttons[0]:
        x, y = pygame.mouse.get_pos()
        #print(x, y)
        x = x // 5;
        y = y // 5;
        color_id = randint(0,1)
        if 0 <= x < WIDTH // 5 and 0 <= y < HEIGHT // 5:
            c[x][y] = 1
    #falling sand
    new_c = [[0] * (WIDTH//5) for _ in range(HEIGHT//5)]
    for x in range(HEIGHT//5):
        for y in range(WIDTH//5):
            color = list(BLOCK[c[x][y]])
            color[0] += randint(0,10)
            color[1] += randint(0,10)
            color[2] += randint(0,10)
            pygame.draw.rect(screen, tuple(color), (x*5, y*5, 5, 5))
            if c[x][y] == 0: continue
            if y + 1 >= HEIGHT//5:
                new_c[x][y] = 1
                continue
            if c[x][y + 1] == 0:
                new_c[x][y + 1] = 1 
            elif x - 1 >= 0 and c[x - 1][y + 1] == 0:
                new_c[x - 1][y + 1] = 1
            elif x + 1 < WIDTH and c[x + 1][y + 1] == 0:
                new_c[x + 1][y + 1] = 1
            else: new_c[x][y] = 1
    c = new_c
    pygame.display.flip()

    clock.tick(30)
pygame.quit()