import pygame
from pygame.locals import *
import random

# game init

window = pygame.display.set_mode((800, 600))
window.fill((37, 176, 74))
pygame.display.set_caption("Snek Game")

# game set

player = pygame.surface.Surface((100, 10))
player.fill("red")
pstats = {
    'x':0,
    'y':0,
    'vx':0,
    'vy':0,
    'width':player.width,
    'height':player.height
}

obj_fall = pygame.surface.Surface((20, 20))
obj_fall.fill("blue")
objstats1 = {
    'x':0,
    'y':0,
    'vx':0,
    'vy':0.2,
    'width':obj_fall.width,
    'height':obj_fall.height
}

grid_size = 20
FPS = 5
game_state = 0

def collision_det(stats_obj1, stats_obj2):
    return (
        stats_obj1['x'] <= (stats_obj2['x'] + stats_obj2['width']) and
        (stats_obj1['x'] + stats_obj1['width']) >= stats_obj2['x'] and
        stats_obj1['y'] <= (stats_obj2['y'] + stats_obj2['height'] + 5) and
        (stats_obj1['y'] + stats_obj1['height']) >= stats_obj2['y']
    )

while True and game_state == 0:
    #input
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                pstats['vx'] = -1
            if event.key == pygame.K_RIGHT:
                pstats['vx'] = 1
            if event.key == pygame.K_UP:
                pstats['vy'] = -1
            if event.key == pygame.K_DOWN:
                pstats['vy'] = 1
            if event.key == pygame.K_r:
                pstats['vx'] *= 2
                pstats['vy'] *= 2
                objstats1['vx'] *= 2
                objstats1['vy'] *= 2
        else:
            pstats['vx'] = 0
            pstats['vy'] = 0
            objstats1['vx'] = 0
            objstats1['vy'] = 1
        if event.type == pygame.QUIT:
            quit(0)
            
    #output
    
    if objstats1['y'] >= window.height or collision_det(pstats, objstats1):
        objstats1['y'] = 0
        objstats1['x'] = random.randint(0, window.width - 10)
        
    if collision_det(pstats, objstats1) == True:
        print("bonk!")
    
    window.fill((37, 176, 74))
    
    if game_state == 0:
        pstats['x'] += grid_size*pstats['vx']
        pstats['y'] += grid_size*pstats['vy']
        
        objstats1['x'] += grid_size*objstats1['vx']
        objstats1['y'] += grid_size*objstats1['vy']
        
        pygame.time.delay(100)
        window.blit(obj_fall, dest=(objstats1['x'], objstats1['y']))
        window.blit(player, dest=(pstats['x'], pstats['y']))
        
    elif game_state == 1:
        pass
    
    pygame.display.flip()