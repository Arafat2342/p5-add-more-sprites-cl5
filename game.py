import pygame
import random

pygame.init()

SCREEN_WIDTH, SCREEN_HEIGHT = 700, 500
PLAYER_START_X = 150
PLAYER_START_Y = 350
PLAYER_SPEED = 5

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('catch the rats')
backgroundImg = pygame.transform.scale(pygame.image.load('background.jpeg').convert(), (SCREEN_WIDTH, SCREEN_HEIGHT))
background_rect = backgroundImg.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2))
running = True
font_size = 50
clock = pygame.time.Clock()

font = pygame.font.SysFont('sans-serif', font_size)
score = 0
gameOver = 'GAME OVER!'
win = 'YOU WIN!'
score_text = font.render('Score: ' + str(score), True, (255, 255, 255))
win_text = font.render(win, True, 'yellow')
over_text = font.render(gameOver, True, 'red')
textX = 10
textY = 10

enemyImg = pygame.transform.scale(pygame.image.load('enemy.png').convert_alpha(), (50, 50))
enemy = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
enemy_width = 50
enemy_height = 50
num_of_enemys = 7

for i in range(num_of_enemys):
    enemy.append(enemyImg) 
    enemyX.append(random.randint(0, SCREEN_WIDTH - enemy_width))
    enemyY.append(random.randint(0, SCREEN_HEIGHT - enemy_height))
    enemyX_change.append(random.choice([1, -1]))
    enemyY_change.append(random.choice([1, -1]))

playerImg = pygame.image.load('player.png').convert_alpha()
playerX = PLAYER_START_X
playerY = PLAYER_START_Y

class Sprite(pygame.sprite.Sprite):

    def __init__(self, width, height):
        super().__init__()

        self.width = width
        self.height = height
        self.image = pygame.transform.scale(playerImg, (width, height))
        self.rect = self.image.get_rect()
    
    def player_control(self, x_change, y_change):

        self.rect.x = max(0, min(self.rect.x + x_change, SCREEN_WIDTH - self.rect.width))
        self.rect.y = max(0, min(self.rect.y + y_change, SCREEN_HEIGHT - self.rect.height))

all_sprites_list = pygame.sprite.Group()
player = Sprite(100, 100)
player.rect.x, player.rect.y = playerX, playerY
all_sprites_list.add(player)

while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT or (e.type == pygame.KEYDOWN and e.key == pygame.K_x):
            running = False

    screen.blit(backgroundImg, background_rect)

    for i in range(num_of_enemys):
        enemyX[i] += enemyX_change[i]   
        enemyY[i] += enemyY_change[i]

        screen.blit(enemy[i], (enemyX[i], enemyY[i]))

        if enemyX[i] <= 0 or enemyX[i] >= SCREEN_WIDTH - enemy_width:
            enemyX_change[i] *= -1
            score -=  1
        if enemyY[i] <= 0 or enemyY[i] >= SCREEN_HEIGHT - enemy_height:
            enemyY_change[i] *= -1   
            score -=  1
        
        enemy_rect = pygame.Rect(enemyX[i], enemyY[i], enemy_width, enemy_height)
        if player.rect.colliderect(enemy_rect):
            score += 1

            enemyX[i] = random.randint(0, SCREEN_WIDTH - enemy_width)
            enemyY[i] = random.randint(0, SCREEN_HEIGHT - enemy_height)
    
    key = pygame.key.get_pressed()
    x_change = ((key[pygame.K_d] - key[pygame.K_a]) + (key[pygame.K_RIGHT] - key[pygame.K_LEFT])) * PLAYER_SPEED
    y_change = ((key[pygame.K_s] - key[pygame.K_w]) + (key[pygame.K_DOWN] - key[pygame.K_UP])) * PLAYER_SPEED
    player.player_control(x_change, y_change)

    all_sprites_list.draw(screen)
    if score == 100:
        screen.blit(win_text, (SCREEN_WIDTH//2 - font_size*2, SCREEN_HEIGHT//2))
    elif score < 0:
        screen.blit(over_text, (SCREEN_WIDTH//2 - font_size*2, SCREEN_HEIGHT//2))

    score_text = font.render('Score: ' + str(score), True, (255, 255, 255))
    screen.blit(score_text, (textX, textY))
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()