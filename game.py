import pygame
import random

# game init

window = pygame.display.set_mode((800, 600))
window.fill((0, 0, 0))
pygame.display.set_caption("Ivy's Snek Game")

# game set

player = pygame.surface.Surface((100, 10))
player.fill("red")
player_x = 0
player_y = 0
player_vx = 0
player_vy = 0

obj_fall = pygame.surface.Surface((20, 20))
obj_fall.fill("blue")
obj_x = 0
obj_y = 0
obj_vx = 0
obj_vy = 0.2

game_state = 0

def collision_det():
    return (
        player_x <= (obj_x + obj_fall.width) and
        (player_x + player.width) >= obj_x and
        player_y <= (obj_y + obj_fall.height + 5) and
        (player_y + player.height) >= obj_y
    )


while True:
    #input
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player_vx = -0.2
            if event.key == pygame.K_RIGHT:
                player_vx = 0.2
            if event.key == pygame.K_UP:
                player_vy = -0.2
            if event.key == pygame.K_DOWN:
                player_vy = 0.2
        else:
            player_vx = 0
            player_vy = 0
        if event.type == pygame.QUIT:
            quit(0)
            
    #output
    
    if obj_y >= window.height or collision_det():
        obj_y = 0
        obj_x = random.randint(0, window.width - 10)
    
    window.fill((255, 255, 255))
    
    if game_state == 0:
        player_x += player_vx
        player_y += player_vy
        window.blit(player, dest=(player_x, player_y))
        
        obj_x += obj_vx
        obj_y += obj_vy
        window.blit(obj_fall, dest=(obj_x, obj_y))
        
    elif game_state == 1:
        pass
    
    pygame.display.flip()