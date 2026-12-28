import pygame

pygame.init()

screen = pygame.display.set_mode((500, 400))

sprite1 = pygame.Rect(100, 150, 50, 50)
sprite2 = pygame.Rect(300, 150, 50, 50)

colour = "red"

def change_colour():
    global colour
    colour = "blue"

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            change_colour()

    screen.fill("white")
    pygame.draw.rect(screen, colour, sprite1)
    pygame.draw.rect(screen, colour, sprite2)
    pygame.display.update()

pygame.quit()