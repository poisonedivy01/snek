import pygame
from pygame.locals import *
import random

# game init

pygame.init()
window = pygame.display.set_mode((800, 600))
window.fill((37, 176, 74))
pygame.display.set_caption("Ivy's Snek Game")
fonts = pygame.font.get_fonts()

# game set

player = pygame.surface.Surface((100, 10))
player.fill("red")
pstats = {
    'x':0,
    'y':0,
    'vx':0,
    'vy':0
}

obj_fall = pygame.surface.Surface((20, 20))
obj_fall.fill("blue")
objstats1 = {
    'x':0,
    'y':0,
    'vx':0,
    'vy':0.2
}

game_state = 0

def collision_det():
    return (
        pstats['x'] <= (objstats1['x'] + obj_fall.width) and
        (pstats['x'] + player.width) >= objstats1['x'] and
        pstats['y'] <= (objstats1['y'] + obj_fall.height + 5) and
        (pstats['y'] + player.height) >= objstats1['y']
    )

fonts = pygame.font.get_fonts()
print(len(fonts))
for i in fonts:
    print(i)

while True and game_state == 0:
    #input
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                pstats['vx'] = -0.2
            if event.key == pygame.K_RIGHT:
                pstats['vx'] = 0.2
            if event.key == pygame.K_UP:
                pstats['vy'] = -0.2
            if event.key == pygame.K_DOWN:
                pstats['vy'] = 0.2
            if event.key == pygame.K_r:
                pstats['vx'] *= 2
                pstats['vy'] *= 2
                objstats1['vx'] *= 2
                objstats1['vy'] *= 2
        else:
            pstats['vx'] = 0
            pstats['vy'] = 0
            objstats1['vx'] = 0
            objstats1['vy'] = 0.2
        if event.type == pygame.QUIT:
            quit(0)
            
    #output
    
    if objstats1['y'] >= window.height or collision_det():
        objstats1['y'] = 0
        objstats1['x'] = random.randint(0, window.width - 10)
        
    while collision_det() == True:
        print("bonk!")
    
    window.fill((37, 176, 74))
    
    if True:
        font1 = pygame.font.SysFont('comicsansms', 25)
        img_a = font1.render('hello world', True, (255, 255, 255))
        window.blit(img_a, dest=(50, 50))
        
    if game_state == 0:
        pstats['x'] += pstats['vx']
        pstats['y'] += pstats['vy']
        window.blit(player, dest=(pstats['x'], pstats['y']))
        
        objstats1['x'] += objstats1['vx']
        objstats1['y'] += objstats1['vy']
        window.blit(obj_fall, dest=(objstats1['x'], objstats1['y']))
        
    elif game_state == 1:
        pass
    
    pygame.display.flip()