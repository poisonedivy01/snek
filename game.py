import pygame
from pygame.locals import *
import random

# game init

pygame.init()
window = pygame.display.set_mode((800, 600))
window.fill((37, 176, 74))
pygame.display.set_caption("Ivy's Snek Game (Prototype)")
grid_size = 20
captures = -1
pygame.font.get_fonts()

# game set

player = pygame.surface.Surface((grid_size, grid_size))
player.fill("red")
pstats = {
    'x':20,
    'y':20,
    'vx':0,
    'vy':0,
    'width':player.width,
    'height':player.height,
    'direct':'EAST'
}

obj_fall = pygame.surface.Surface((grid_size, grid_size))
obj_fall.fill("blue")
objstats1 = {
    'x':0,
    'y':0,
    'vx':0,
    'vy':0,
    'width':obj_fall.width,
    'height':obj_fall.height
}


FPS = 180
game_state = 0
font_gameover = pygame.font.SysFont('comicsansms', 50)
game_over = font_gameover.render('Game Over!', True, 'BLUE')
font_redo = pygame.font.SysFont('comicsansms', 35)
redo = font_redo.render('Press R to restart', True, 'BLUE')
running = True
font_scorecount = pygame.font.SysFont('comicsansms', 30)
score_count = font_scorecount.render(f'Score: {captures}', True, 'YELLOW')
last_key = 'd'

# function definitions 

def collision_det(stats_obj1, stats_obj2):
    return (
        stats_obj1['x'] <= (stats_obj2['x'] + stats_obj2['width']) and
        (stats_obj1['x'] + stats_obj1['width']) >= stats_obj2['x'] and
        stats_obj1['y'] <= (stats_obj2['y'] + stats_obj2['height']) and
        (stats_obj1['y'] + stats_obj1['height']) >= stats_obj2['y']
    )
    
def inbounds_x(obj):
    return (
        obj['x'] < window.width and
        obj['x'] > 0
    )

def inbounds_y(obj):
    return (
        obj['y'] < window.height and
        obj['y'] > 0
    )

def game_reset():
    global pstats, objstats1, captures, game_state
    pstats = {
        'x':20,
        'y':20,
        'vx':0,
        'vy':0,
        'width':player.width,
        'height':player.height,
        'direct':'EAST'
    }
    
    objstats1 = {
        'x':0,
        'y':0,
        'vx':0,
        'vy':0,
        'width':obj_fall.width,
        'height':obj_fall.height
    }
    
    captures = -1
    game_state = 0
    
while running:
    #input
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN and game_state == 0:
            if event.key == pygame.K_LEFT or event.key == pygame.K_a and not last_key == 'd':
                pstats['direct'] = 'WEST'
                last_key = 'a'
            if event.key == pygame.K_RIGHT or event.key == pygame.K_d and not last_key == 'a':
                pstats['direct'] = 'EAST'
                last_key = 'd'
            if event.key == pygame.K_UP or event.key == pygame.K_w and not last_key == 's':
                pstats['direct'] = 'NORTH'
                last_key = 'w'
            if event.key == pygame.K_DOWN or event.key == pygame.K_s and not last_key == 'w':
                pstats['direct'] = 'SOUTH'
                last_key = 's'
        if pstats['direct'] == 'EAST' and inbounds_x(pstats):
            pstats['vx'] = 2
            pstats['vy'] = 0
        elif pstats['direct'] == 'SOUTH' and inbounds_y(pstats):
            pstats['vy'] = 2
            pstats['vx'] = 0
        elif pstats['direct'] == 'WEST' and inbounds_x(pstats):
            pstats['vx'] = -2
            pstats['vy'] = 0
        elif pstats['direct'] == 'NORTH' and inbounds_y(pstats):
            pstats['vy'] = -2
            pstats['vx'] = 0
            
        if pstats['x'] > window.width + 20 or pstats['y'] > window.height + 20:
            pstats['vx'] = 0
            pstats['vy'] = 0

        else:
            objstats1['vx'] = 0
            objstats1['vy'] = 0
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and game_state == 1:
            if event.key == K_r:
                game_reset()
            
    #output
    
    if collision_det(pstats, objstats1):
        objstats1['y'] = random.randrange(20, window.height - 19, 20)
        objstats1['x'] = random.randrange(20, window.width - 19, 20)
        print(captures)
        captures += 1
        
    window.fill((37, 176, 74))
    
    if not inbounds_y(pstats) or not inbounds_x(pstats):
        game_state = 1
        pstats['x'] = 1000
        pstats['y'] = 1000 
        pstats['vx'] = 0 
        pstats['vy'] = 0
        
    if True and game_state == 0:
        
        if inbounds_x(pstats):
            pstats['x'] += grid_size*pstats['vx']
        if inbounds_y(pstats):
            pstats['y'] += grid_size*pstats['vy']
        
        if inbounds_x(objstats1):
            objstats1['x'] += grid_size*objstats1['vx']
        if inbounds_y(objstats1):
            objstats1['y'] += grid_size*objstats1['vy']
            
        pygame.time.delay(FPS)
        window.blit(obj_fall, dest=(objstats1['x'], objstats1['y']))
        window.blit(player, dest=(pstats['x'], pstats['y']))
        score_count = font_scorecount.render(f'Score: {captures}', True, 'YELLOW')
        window.blit(score_count, dest=(0, 0))
        
        pygame.display.flip()
        
    if game_state == 1:
        pygame.time.delay(FPS)
        window.blit(game_over, dest=(280, 160))
        window.blit(redo, dest=(260, 220))
        pygame.display.flip()
        
pygame.quit()