import pygame
import random

pygame.init()

WIDTH, HEIGHT = 400, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

block = 20
snake = [(100, 100)]
direction = (block, 0)

score = 0

def spawn_food():
    while True:
        x = random.randrange(0, WIDTH, block)
        y = random.randrange(0, HEIGHT, block)
        if (x, y) not in snake:
            weight = random.choice([1, 2, 3])
            return {"pos": (x, y), "weight": weight, "timer": 100}

food = spawn_food()

running = True
while running:
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        direction = (0, -block)
    if keys[pygame.K_DOWN]:
        direction = (0, block)
    if keys[pygame.K_LEFT]:
        direction = (-block, 0)
    if keys[pygame.K_RIGHT]:
        direction = (block, 0)

    head = (snake[0][0] + direction[0], snake[0][1] + direction[1])

    
    if head[0] < 0 or head[1] < 0 or head[0] >= WIDTH or head[1] >= HEIGHT:
        running = False
    if head in snake:
        running = False

    snake.insert(0, head)

    
    if head == food["pos"]:
        score += food["weight"]
        food = spawn_food()
    else:
        snake.pop()

    food["timer"] -= 1
    if food["timer"] <= 0:
        food = spawn_food()
    for s in snake:
        pygame.draw.rect(screen, (0, 255, 0), (*s, block, block))

    pygame.draw.rect(screen, (255, 0, 0), (*food["pos"], block, block))

    pygame.display.set_caption(f"Score: {score}")

    pygame.display.flip()
    clock.tick(7)

pygame.quit()