import pygame, random

pygame.init()
screen = pygame.display.set_mode((500, 400))

player = pygame.Rect(250, 200, 40, 40)
enemies = [pygame.Rect(random.randint(0, 460), random.randint(0, 360), 40, 40) for i in range(7)]

score = 0

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()

    screen.fill("white")
    pygame.draw.rect(screen, "blue", player)

    for enemy in enemies:
        pygame.draw.rect(screen, "red", enemy)
        if player.colliderect(enemy):
            score += 1
            enemy.x = random.randint(0, 460)
            enemy.y = random.randint(0, 360)

    pygame.display.update()