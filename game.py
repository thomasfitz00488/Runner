import pygame
from sys import exit
from random import randint

def display_score():
    current_time = int(pygame.time.get_ticks() / 1000) - start_time
    score_surface = test_font.render('Score:  ' f'{current_time}', False, (64, 64, 64))
    score_rectangle = score_surface.get_rect(center = (400,50))
    screen.blit(score_surface, score_rectangle)
    return current_time

def obstacle_movement(obstacle_list):
    if obstacle_list:
        for obstacle_rect in obstacle_list:
            obstacle_rect.x -= 5

            if obstacle_rect.bottom == 210:
                screen.blit(fly_surface, obstacle_rect)
            else:
                screen.blit(snail_surface, obstacle_rect)
        obstacle_list = [obstacle for obstacle in obstacle_list if obstacle.x > -50]
        return obstacle_list
    else:
        return []
    
def collisions(player, obstacles):
    if obstacles:
        for obstacle_rect in obstacles:
            if player.colliderect(obstacle_rect):
                return False
    return True
    

def player_animation():
    #play walking animation if on floor, or jump if player in air
    global player_surface, player_index
    if player_rectangle.bottom == 300:
        player_index += 0.1
        if player_index >= len(player_walk):
            player_index = 0
        player_surface = player_walk[int(player_index)]
    else:
        player_surface = player_jump



pygame.init()
screen = pygame.display.set_mode((800,400))
pygame.display.set_caption('Runner')
clock = pygame.time.Clock()
test_font = pygame.font.Font('font/Pixeltype.ttf', 50)
game_active = False
start_time = 0
score = 0

sky_surface = pygame.image.load('graphics/Sky.png').convert_alpha()
ground_surface = pygame.image.load('graphics/ground.png').convert_alpha()

#score_surface = test_font.render('My game', False, (64,64,64))
#score_rectangle = score_surface.get_rect(center = (400, 50))

snail_surface = pygame.image.load('graphics/snail/snail1.png').convert_alpha()
#snail_x_pos = 600
#snail_rectangle = snail_surface.get_rect(midbottom=(snail_x_pos, 300))

fly_surface = pygame.image.load('graphics/fly/fly1.png').convert_alpha()

obstacle_rectangle_list = []

player_walk1 = pygame.image.load('graphics/player/player_walk_1.png').convert_alpha()
player_walk2 = pygame.image.load('graphics/player/player_walk_2.png').convert_alpha()
player_walk = [player_walk1, player_walk2]
player_index = 0
player_jump = pygame.image.load('graphics/player/jump.png').convert_alpha()
player_surface = player_walk[player_index]
player_rectangle = player_surface.get_rect(midbottom=(80,300))
player_gravity = 0

player_stand = pygame.image.load('graphics/player/player_stand.png').convert_alpha()
#player_stand = pygame.transform.scale(player_stand, (200, 400))
player_stand_rectangle = player_stand.get_rect(center = (400,200))

game_name = test_font.render('Pixel Runner', False, (111,196,169))
game_name_rectangle = game_name.get_rect(center = (400, 50))
instructions_surface = test_font.render('Press SPACE to jump and try to avoid the obstacles!', False, (111,196,169))
instructions_rectangle = instructions_surface.get_rect(center=(400, 300))
instructions_surface2 = test_font.render('Press SPACE to begin!', False, (64,64,64))
instructions_rectangle2 = instructions_surface2.get_rect(center=(400, 350))

obstacle_timer = pygame.USEREVENT + 1
pygame.time.set_timer(obstacle_timer, 1500)

while True:
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if game_active:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if player_rectangle.collidepoint(event.pos) and player_rectangle.bottom >= 300:
                    print('collision')
                    player_gravity = -20
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and player_rectangle.bottom >= 300:
                    player_gravity = -20  
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                 game_active = True
                 #snail_rectangle.left = 800
                 start_time = int(pygame.time.get_ticks() / 1000)
        
        if event.type == obstacle_timer and game_active:
            if randint(0,2):
                obstacle_rectangle_list.append(snail_surface.get_rect(bottomright = (randint(900, 1100),300)))
            else:
                obstacle_rectangle_list.append(fly_surface.get_rect(bottomright = (randint(900, 1100),210)))

    
    
    if game_active:
        screen.blit(sky_surface, (0, 0))
        screen.blit(ground_surface, (0, 300))
        #pygame.draw.rect(screen, '#c0e8ec', score_rectangle.inflate(6,6),6)
        #pygame.draw.rect(screen, '#c0e8ec', score_rectangle)
        #screen.blit(score_surface, score_rectangle)
        score = display_score()
        
        #snail_rectangle.left -= 4
        #if snail_rectangle.right <= 0:
        #    snail_rectangle.left = 800
        #screen.blit(snail_surface, snail_rectangle)

        #player
        player_gravity += 1
        player_rectangle.bottom += player_gravity
        if player_rectangle.bottom >= 300:
            player_rectangle.bottom = 300
        player_animation()
        screen.blit(player_surface, player_rectangle)

        #obstacle movement
        obstacle_rectangle_list = obstacle_movement(obstacle_rectangle_list)

        #collisions
        #if snail_rectangle.colliderect(player_rectangle):
       #     game_active=False
        game_active = collisions(player_rectangle, obstacle_rectangle_list)
    
    else:
        #pygame.quit()
        #exit()
        screen.fill((94,129,162))
        screen.blit(player_stand, player_stand_rectangle)
        obstacle_rectangle_list.clear()
        player_rectangle.midbottom = (80, 300)
        player_gravity = 0
        score_message = test_font.render(f'Final score: {score}', False, (111,196,169))
        score_message_rectangle = score_message.get_rect(center = (400,330))
        screen.blit(game_name, game_name_rectangle)
        if score == 0:
            screen.blit(instructions_surface, instructions_rectangle)
            screen.blit(instructions_surface2, instructions_rectangle2)
        else:
            screen.blit(score_message, score_message_rectangle)
    

    

    pygame.display.update()
    clock.tick(60)
