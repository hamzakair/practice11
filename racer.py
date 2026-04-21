import pygame
import random

pygame.init()

WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 30)


player = pygame.Rect(180, 500, 50, 70)


enemy = pygame.Rect(180, 0, 50, 70)
enemy_speed = 5


coins = []
coin_timer = 0

score = 0
running = True

while running:
    screen.fill((30, 30, 30))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x -= 5
    if keys[pygame.K_RIGHT]:
        player.x += 5

    
    if player.x < 0:
        player.x = 0
    if player.x > WIDTH - player.width:
        player.x = WIDTH - player.width

    
    coin_timer += 1
    if coin_timer > 35:
        x = random.randint(0, WIDTH - 20)
        weight = random.choice([1, 2, 3]) 
        coins.append([pygame.Rect(x, 0, 20, 20), weight])
        coin_timer = 0

    
    for coin in coins[:]:
        coin[0].y += 5

        if coin[0].colliderect(player):
            score += coin[1]
            coins.remove(coin)

        elif coin[0].y > HEIGHT:
            coins.remove(coin)

    
    enemy.y += enemy_speed

    if enemy.y > HEIGHT:
        enemy.y = 0
        enemy.x = random.randint(0, WIDTH - enemy.width)

    
    enemy_speed = 5 + score // 10

    
    if player.colliderect(enemy):
        font_big = pygame.font.SysFont(None, 60)
        text = font_big.render("GAME OVER", True, (255, 0, 0))
        screen.blit(text, (60, 250))
        pygame.display.flip()
        pygame.time.delay(1500)
        running = False
    pygame.draw.rect(screen, (0, 255, 0), player)
    pygame.draw.rect(screen, (255, 0, 0), enemy)

    for coin in coins:
        pygame.draw.circle(screen, (255, 215, 0), coin[0].center, 10)

        
        t = font.render(str(coin[1]), True, (0, 0, 0))
        screen.blit(t, coin[0].topleft)

    
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))

    pygame.display.flip()
    clock.tick(60)


pygame.quit()