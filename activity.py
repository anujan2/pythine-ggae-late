import pygame
import random

pygame.init()

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

player = pygame.Rect(400, 300, 50, 50)

enemies = []
for i in range(7):
    x = random.randint(0, 750)
    y = random.randint(0, 550)
    enemies.append(pygame.Rect(x, y, 40, 40))

score = 0
font = pygame.font.SysFont(None, 40)

running = True
while running:
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x -= 5
    if keys[pygame.K_RIGHT]:
        player.x += 5
    if keys[pygame.K_UP]:
        player.y -= 5
    if keys[pygame.K_DOWN]:
        player.y += 5

    pygame.draw.rect(screen, (0, 255, 0), player)

    for i in range(len(enemies)):
        enemy = enemies[i]
        pygame.draw.rect(screen, (255, 0, 0), enemy)

        if player.colliderect(enemy):
            score += 1
            enemies[i] = pygame.Rect(
                random.randint(0, 750),
                random.randint(0, 550),
                40,
                40
            )

    text = font.render("Score: " + str(score), True, (255, 255, 255))
    screen.blit(text, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()